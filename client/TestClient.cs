// Client tam de thu mod: chon cau hinh ben ngoai, vao thang tran qua CnCNet Spawner (-SPAWN), khong qua menu.
// Chi dung cu phap C# 5 de bo bien dich san co cua Windows (.NET Framework 4) dich duoc. Xem docs/TEST_CLIENT.md.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Net;
using System.Security.Cryptography;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading;
using System.Windows.Forms;

namespace RA2TestClient
{
    // ---------------------------------------------------------------- INI: sua tung dong, giu nguyen phan con lai
    class Ini
    {
        public static readonly Encoding Raw = Encoding.GetEncoding(28591);
        readonly List<string> lines = new List<string>();
        public Ini(string text) { if (text.Length > 0) lines.AddRange(text.Replace("\r\n", "\n").Replace('\r', '\n').TrimEnd('\n').Split('\n')); }
        public static Ini Load(string path) { return new Ini(File.Exists(path) ? File.ReadAllText(path, Raw) : ""); }
        public void Save(string path) { File.WriteAllText(path, ToString(), Raw); }
        public override string ToString() { return string.Join("\r\n", lines.ToArray()) + "\r\n"; }
        static string Code(string l) { int i = l.IndexOf(';'); return (i < 0 ? l : l.Substring(0, i)).Trim(); }
        static string Head(string l) { string c = Code(l); int e = c.IndexOf(']'); return c.StartsWith("[") && e > 0 ? c.Substring(1, e - 1).Trim() : null; }
        bool Find(string sec, out int a, out int b)
        {
            a = b = -1;
            for (int i = 0; i < lines.Count; i++)
            {
                string h = Head(lines[i]); if (h == null) continue;
                if (a >= 0) { b = i; return true; }
                if (string.Equals(h, sec, StringComparison.OrdinalIgnoreCase)) a = i;
            }
            if (a >= 0) b = lines.Count;
            return a >= 0;
        }
        public List<KeyValuePair<string, string>> Items(string sec)
        {
            var r = new List<KeyValuePair<string, string>>(); bool on = false;                                       // gom ca cac muc trung ten
            foreach (string l in lines)
            {
                string h = Head(l); if (h != null) { on = string.Equals(h, sec, StringComparison.OrdinalIgnoreCase); continue; }
                if (!on) continue; string c = Code(l); int e = c.IndexOf('='); if (e > 0) r.Add(new KeyValuePair<string, string>(c.Substring(0, e).Trim(), c.Substring(e + 1).Trim()));
            }
            return r;
        }
        public string Get(string sec, string key, string def)
        {
            foreach (var p in Items(sec)) if (string.Equals(p.Key, key, StringComparison.OrdinalIgnoreCase)) return p.Value;
            return def;
        }
        public List<string> Sections() { return lines.Select(Head).Where(h => h != null).ToList(); }
        public void Set(string sec, string key, string val)
        {
            int a, b; if (!Find(sec, out a, out b)) { if (lines.Count > 0) lines.Add(""); lines.Add("[" + sec + "]"); lines.Add(key + "=" + val); return; }
            for (int i = a + 1; i < b; i++) { string c = Code(lines[i]); int e = c.IndexOf('='); if (e > 0 && string.Equals(c.Substring(0, e).Trim(), key, StringComparison.OrdinalIgnoreCase)) { lines[i] = key + "=" + val; return; } }
            Append(a, b, key + "=" + val);
        }
        void Append(int a, int b, string line) { while (b > a + 1 && Code(lines[b - 1]).Length == 0) b--; lines.Insert(b, line); }
        // danh sach danh so: them neu chua co, cap so moi
        public void AddToList(string sec, string val, bool plus)
        {
            var it = Items(sec); if (it.Any(p => string.Equals(p.Value, val, StringComparison.OrdinalIgnoreCase))) return;
            int a, b; if (plus && Find(sec, out a, out b)) { Append(a, b, "+=" + val); return; }
            if (plus) { Set(sec, "+", val); return; }
            int n = -1, k; foreach (var p in it) if (int.TryParse(p.Key, out k)) n = Math.Max(n, k);
            Set(sec, (n + 1).ToString(), val);
        }
        // tron file mod (dung "+=") vao INI da tron san; chay lai nhieu lan van ra mot ket qua
        void Fold()
        {
            var first = new Dictionary<string, List<string>>(StringComparer.OrdinalIgnoreCase); var order = new List<List<string>>(); var cur = new List<string>(); order.Add(cur);
            foreach (string l in lines) { string h = Head(l); if (h == null) { cur.Add(l); continue; } if (!first.TryGetValue(h, out cur)) { cur = new List<string> { l }; first[h] = cur; order.Add(cur); } }
            lines.Clear(); foreach (var o in order) lines.AddRange(o);
        }
        public void Merge(Ini mod, bool plus)
        {
            Fold();
            foreach (string s in mod.Sections().Distinct(StringComparer.OrdinalIgnoreCase))
                foreach (var p in mod.Items(s)) if (p.Key == "+") AddToList(s, p.Value, plus); else Set(s, p.Key, p.Value);
        }
    }

    class Item { public string Id, Name; public int Count, W, H; }

    class Units
    {
        public readonly Dictionary<string, List<Item>> G = new Dictionary<string, List<Item>>();
        public Units(string path)
        {
            Ini ini = Ini.Load(path);
            foreach (string s in ini.Sections())
                G[s] = ini.Items(s).Select(p => { string[] f = p.Value.Split('|'); return new Item { Id = p.Key, Name = f[0], Count = int.Parse(f[1]), W = f.Length > 2 ? int.Parse(f[2]) : 1, H = f.Length > 3 ? int.Parse(f[3]) : 1 }; }).ToList();
        }
    }

    enum Mode { Range, Skirmish, MapFile }

    class Setup
    {
        public Mode Mode = Mode.Range; public string MapFile = "";
        public int Side = 0, Color = 2, Credits = 100000, Speed = 1, Enemy = 0, EnemySide = 8, Rank = 0, Health = 256, Seed = 0;
        public bool FastBuild = true, FightBack = false;
        public Dictionary<string, List<Item>> Pick = new Dictionary<string, List<Item>>();
        public List<Item> Of(string g) { return Pick.ContainsKey(g) ? Pick[g].Where(i => i.Count > 0).ToList() : new List<Item>(); }
    }

    // ---------------------------------------------------------------- Ban do phang tu sinh
    static class MapMaker
    {
        const int Chunk = 8192;
        // LZO1X chi gom doan nguyen van: dai hon ban nen that nhung hop le va don gian
        static byte[] LzoStore(byte[] src, int off, int n)
        {
            var o = new List<byte>(n + 64);
            if (n <= 238) o.Add((byte)(17 + n)); else { o.Add(0); int r = n - 18; while (r > 255) { o.Add(0); r -= 255; } o.Add((byte)r); }
            for (int i = 0; i < n; i++) o.Add(src[off + i]);
            o.Add(0x11); o.Add(0); o.Add(0); return o.ToArray();
        }
        static byte[] Format80(byte[] src, int off, int n)
        {
            var o = new List<byte>(); int i = 0;
            while (i < n)
            {
                int j = i; while (j < n && src[off + j] == src[off + i]) j++;
                if (j - i > 3) { o.Add(0xFE); o.Add((byte)((j - i) & 255)); o.Add((byte)((j - i) >> 8)); o.Add(src[off + i]); i = j; continue; }
                int k = i; while (k < n && k - i < 63 && !(k + 3 < n && src[off + k] == src[off + k + 1] && src[off + k] == src[off + k + 2] && src[off + k] == src[off + k + 3])) k++;
                o.Add((byte)(0x80 | (k - i))); for (; i < k; i++) o.Add(src[off + i]);
            }
            o.Add(0x80); return o.ToArray();
        }
        static void Pack(StringBuilder sb, string sec, byte[] raw, bool lzo)
        {
            var ms = new MemoryStream();
            for (int p = 0; p < raw.Length; p += Chunk)
            {
                int n = Math.Min(Chunk, raw.Length - p); byte[] c = lzo ? LzoStore(raw, p, n) : Format80(raw, p, n);
                ms.WriteByte((byte)c.Length); ms.WriteByte((byte)(c.Length >> 8)); ms.WriteByte((byte)n); ms.WriteByte((byte)(n >> 8)); ms.Write(c, 0, c.Length);
            }
            string b = Convert.ToBase64String(ms.ToArray()); sb.Append("\r\n[" + sec + "]\r\n"); int line = 1;
            for (int i = 0; i < b.Length; i += 70) sb.Append(line++).Append('=').Append(b, i, Math.Min(70, b.Length - i)).Append("\r\n");
        }
        public static bool Inside(int x, int y, int w, int h) { int dx = x - y + w - 1, dy = x + y - w - 1; return dx >= 6 && dx < 2 * w - 7 && dy >= 10 && dy < 2 * h - 12; }

        // xep cac khoi nha thanh hang, chua loi di 2 o
        static List<Rectangle> Rows(List<Item> it, int x0, int x1, int y0)
        {
            var r = new List<Rectangle>(); int x = x0, y = y0, tall = 0;
            foreach (Item i in it) { if (x + i.W > x1) { x = x0; y += tall + 2; tall = 0; } r.Add(new Rectangle(x, y, i.W, i.H)); x += i.W + 2; tall = Math.Max(tall, i.H); }
            return r;
        }
        static List<Item> Expand(List<Item> l) { return l.SelectMany(i => Enumerable.Repeat(i, i.Count)).ToList(); }

        public static string Build(Setup s)
        {
            bool range = s.Mode == Mode.Range; int w = range ? 80 : 110, h = w;
            int[][] start = range ? new[] { new[] { 80, 78 }, new[] { 80, 48 } } : new[] { new[] { 110, 155 }, new[] { 110, 67 } };
            var st = new List<string>(); var un = new List<string>(); var inf = new List<string>();
            string me = "<Player @ A>", foe = "<Player @ B>"; var used = new HashSet<int>(); Action<int, int, int, int> take = (x, y, bw, bh) => { for (int j = 0; j < bh; j++) for (int i = 0; i < bw; i++) used.Add((y + j) * 512 + x + i); };
            foreach (int[] p in start) take(p[0] - 1, p[1] - 1, 3, 3);                                                                  // cho MCV dau tran
            if (range)
            {
                var own = s.Of("Buildings").Where(b => b.W > 0).ToList(); int power = Math.Max(1, own.Count(b => b.Id != "GAPOWR") / 2);
                var list = new List<Item>(); foreach (Item b in own) list.AddRange(Enumerable.Repeat(b, b.Id == "GAPOWR" ? power : 1));
                bool drop = s.Of("Buildings").Any(b => b.Id == "USDROP"); var spots = Rows(list, 64, 98, 84);
                for (int i = 0; i < list.Count; i++)
                {
                    bool up = drop && list[i].Id == "AMRADR";
                    st.Add(string.Join(",", new[] { me, list[i].Id, s.Health.ToString(), spots[i].X.ToString(), spots[i].Y.ToString(), "64", "None", "0", "0", "1", up ? "1" : "0", "0", up ? "USDROP" : "None", "None", "None", "0", "0" }));
                }
                Troops(un, inf, used, me, Expand(s.Of("Vehicles")), Expand(s.Of("Infantry")), 66, 96, new[] { 80, 82, 78, 72, 70, 68 }, new[] { 76, 74 }, "0", s.Rank, s.Health, "Guard");
                // ben kia: luon co nha chinh va dien de tran khong ket thuc va nha phong thu co dien
                string m = s.FightBack ? "Guard" : "Sleep"; int bx = 72;
                st.Add(foe + ",NACNST,256,70,42,64,None,0,0,1,0,0,None,None,None,0,0"); st.Add(foe + ",NAPOWR,256,78,42,64,None,0,0,1,0,0,None,None,None,0,0"); st.Add(foe + ",NAPOWR,256,83,42,64,None,0,0,1,0,0,None,None,None,0,0");
                foreach (Item b in Expand(s.Of("TargetBuildings"))) { st.Add(foe + "," + b.Id + ",256," + bx + ",55,64,None,0,0,1,0,0,None,None,None,0,0"); bx += b.W + 2; }
                Troops(un, inf, used, foe, Expand(s.Of("TargetVehicles")), Expand(s.Of("TargetInfantry")), 70, 94, new[] { 60, 58, 52, 50, 48 }, new[] { 63, 65 }, "128", 0, 256, m);
            }
            var sb = new StringBuilder(); string nl = "\r\n";
            sb.Append("; Tu sinh boi client thu mod" + nl + "[Basic]" + nl + "Name=US Test Range" + nl + "Author=Test Client" + nl + "NewINIFormat=4" + nl + "RequiredAddOn=1" + nl + "MultiplayerOnly=1" + nl + "GameMode=standard" + nl + "MinPlayer=2" + nl + "MaxPlayer=2" + nl + "Percent=0" + nl + "InitTime=10000" + nl + "HomeCell=98" + nl + "AltHomeCell=99" + nl + "Official=no" + nl + "EndOfGame=no" + nl + "FreeRadar=" + (range ? "yes" : "no") + nl + "SkipScore=yes" + nl + "TiberiumGrowthEnabled=yes" + nl + "IgnoreGlobalAITriggers=" + (s.Enemy == 0 ? "yes" : "no") + nl);
            sb.Append(nl + "[Map]" + nl + "Theater=TEMPERATE" + nl + "Size=0,0," + w + "," + h + nl + "LocalSize=2,5," + (w - 4) + "," + (h - 9) + nl);
            sb.Append(nl + "[Header]" + nl + "Width=" + w + nl + "Height=" + h + nl + "StartX=2" + nl + "StartY=5" + nl + "NumberStartingPoints=2" + nl);
            for (int i = 0; i < 8; i++) sb.Append("Waypoint" + (i + 1) + "=" + (i < 2 ? start[i][0] + "," + start[i][1] : "0,0") + nl);
            sb.Append(nl + "[Lighting]" + nl + "Ambient=0.950000" + nl + "Red=1.000000" + nl + "Green=1.000000" + nl + "Blue=1.000000" + nl + "Ground=0.000000" + nl + "Level=0.032000" + nl + "IonAmbient=0.950000" + nl + "IonRed=1.000000" + nl + "IonGreen=1.000000" + nl + "IonBlue=1.000000" + nl + "IonGround=0.000000" + nl + "IonLevel=0.032000" + nl);
            sb.Append(nl + "[SpecialFlags]" + nl + "TiberiumGrows=yes" + nl + "TiberiumSpreads=yes" + nl + "DestroyableBridges=yes" + nl + "MCVDeploy=yes" + nl + "InitialVeteran=no" + nl + "FogOfWar=no" + nl + "Inert=no" + nl);
            sb.Append(nl + "[Waypoints]" + nl); for (int i = 0; i < 2; i++) sb.Append(i + "=" + (start[i][1] * 1000 + start[i][0]) + nl); foreach (int hc in new[] { 98, 99 }) sb.Append(hc + "=" + (start[0][1] * 1000 + start[0][0]) + nl);
            foreach (var g in new[] { new KeyValuePair<string, List<string>>("Structures", st), new KeyValuePair<string, List<string>>("Units", un), new KeyValuePair<string, List<string>>("Infantry", inf) })
                if (g.Value.Count > 0) { sb.Append(nl + "[" + g.Key + "]" + nl); for (int i = 0; i < g.Value.Count; i++) sb.Append(i + "=" + g.Value[i] + nl); }

            var iso = new byte[(2 * w - 1) * h * 11 + 4]; int q = 0;
            for (int dy = 0; dy < 2 * h; dy++) for (int dx = dy & 1; dx <= 2 * w - 2; dx += 2)
            {
                int x = (dx + dy + 2) / 2, y = (dy - dx + 2 * w) / 2; iso[q] = (byte)x; iso[q + 1] = (byte)(x >> 8); iso[q + 2] = (byte)y; iso[q + 3] = (byte)(y >> 8); q += 11;    // o dat trong, cao do 0
            }
            Pack(sb, "IsoMapPack5", iso, true);
            var ov = new byte[262144]; var od = new byte[262144]; for (int i = 0; i < ov.Length; i++) ov[i] = 255;
            var fields = range ? new[] { new[] { 57, 88 } } : new[] { new[] { 122, 158 }, new[] { 98, 158 }, new[] { 122, 64 }, new[] { 98, 64 }, new[] { 130, 111 }, new[] { 90, 111 } };
            foreach (int[] f in fields) for (int y = -5; y <= 5; y++) for (int x = -5; x <= 5; x++)
                if (x * x + y * y <= 27 && Inside(f[0] + x, f[1] + y, w, h)) { int c = (f[1] + y) * 512 + f[0] + x; ov[c] = (byte)(102 + (x * 7 + y * 13 + 200) % 20); od[c] = (byte)(x * x + y * y < 12 ? 11 : 6); }     // TIB01..TIB20 = 102..121
            Pack(sb, "OverlayPack", ov, false); Pack(sb, "OverlayDataPack", od, false);
            return Overrides(sb.ToString(), s);
        }
        // xep quan thanh hang can giua, bo qua o da co vat khac; het cho thi thoi
        static IEnumerable<Point> Spots(HashSet<int> used, int n, int x0, int x1, int[] rows)
        {
            int step = Math.Max(2, Math.Min(4, (x1 - x0) / Math.Max(1, n))), cols = (x1 - x0) / step + 1, off = n < cols ? (x1 - x0 - step * (n - 1)) / 2 : 0;
            foreach (int y in rows) for (int c = 0; c < cols; c++) { int x = x0 + off + c * step; if (x <= x1 && used.Add(y * 512 + x)) yield return new Point(x, y); }
        }
        static void Troops(List<string> un, List<string> inf, HashSet<int> used, string who, List<Item> v, List<Item> t, int x0, int x1, int[] rv, int[] ri, string face, int rank, int health, string mission)
        {
            var groups = t.Select((i, k) => new { i.Id, k }).GroupBy(a => a.Id).SelectMany(g => g.Select((a, k) => new { a.Id, k = k / 3 }).GroupBy(a => a.k).Select(q => new { Id = g.Key, N = q.Count() })).ToList();      // moi o toi da 3 linh cung loai
            foreach (var q in groups.Zip(Spots(used, groups.Count, x0, x1, ri), (a, p) => new { a, p })) for (int k = 0; k < q.a.N; k++) inf.Add(who + "," + q.a.Id + "," + health + "," + q.p.X + "," + q.p.Y + "," + (k + 2) + "," + mission + "," + face + ",None," + rank + ",-1,0,0,0");
            foreach (var q in v.Zip(Spots(used, v.Count, x0, x1, rv), (a, p) => new { a, p })) un.Add(who + "," + q.a.Id + "," + health + "," + q.p.X + "," + q.p.Y + "," + face + "," + mission + ",None," + rank + ",-1,0,-1,0,0");
        }
        // phan chinh luat chi co tac dung trong tran nay
        public static string Overrides(string map, Setup s)
        {
            var ini = new Ini(map);
            if (s.FastBuild) ini.Set("General", "BuildSpeed", ".02");
            if (s.Enemy == 0)
            {
                ini.Set("Basic", "IgnoreGlobalAITriggers", "yes");
                foreach (string k in new[] { "SuperWeapons", "Production", "GuardArea", "RepairSell", "AutoCrush", "Scatter", "ContentScan", "Aircraft", "SellBack" }) ini.Set("IQ", k, "99");      // AI dung yen lam bia
            }
            return ini.ToString();
        }
    }

    // ---------------------------------------------------------------- Moi viec dung toi thu muc game
    class Game
    {
        public const string Home = "_mod_client", SpawnerDll = "CnCNet-Spawner.dll";
        static string Env(string k, string d) { string v = Environment.GetEnvironmentVariable(k); return string.IsNullOrEmpty(v) ? d : v; }
        static readonly string ModZip = Env("RA2TC_MOD", "https://codeload.github.com/RulerVN2/ra2-yr-mod/zip/refs/heads/main");
        static readonly string SpawnerApi = Env("RA2TC_SPAWNER", "https://api.github.com/repos/CnCNet/yrpp-spawner/releases/latest");
        public readonly string Dir;
        public Game(string dir) { Dir = dir; }
        public string P(params string[] a) { return a.Aggregate(Dir, Path.Combine); }
        public bool Has(string f) { return File.Exists(P(f)); }
        public string Commit { get { return File.Exists(P(Home, "version.txt")) ? File.ReadAllText(P(Home, "version.txt")).Trim() : ""; } }

        public string SpawnIni(Setup s)
        {
            var b = new StringBuilder(); Action<string, object> k = (a, v) => b.Append(a + "=" + v + "\r\n"); bool ai = s.Mode != Mode.Range;
            b.Append("[Settings]\r\n"); k("Name", "Tester"); k("Scenario", "spawnmap.ini"); k("UIMapName", s.Mode == Mode.Range ? "US Test Range" : s.Mode == Mode.Skirmish ? "Flat Skirmish" : Path.GetFileNameWithoutExtension(s.MapFile)); k("UIGameMode", "Battle"); k("GameMode", 1);
            k("Side", s.Side); k("Color", s.Color); k("Credits", s.Credits); k("GameSpeed", s.Speed); k("TechLevel", 10); k("UnitCount", 0); k("AIPlayers", 1); k("AIDifficulty", 1); k("Seed", s.Seed); k("Bases", "yes");
            k("ShortGame", ai ? "yes" : "no"); k("Superweapons", "yes"); k("MCVRedeploy", "yes"); k("BuildOffAlly", "yes"); k("BridgeDestroy", "yes"); k("Crates", "no"); k("SkipScoreScreen", "yes"); k("IsSinglePlayer", "no"); k("Host", "yes"); k("Port", 0);
            b.Append("\r\n[HouseHandicaps]\r\n"); k("Multi2", s.Enemy == 0 ? 2 : 3 - s.Enemy); b.Append("\r\n[HouseCountries]\r\n"); k("Multi2", s.EnemySide); b.Append("\r\n[HouseColors]\r\n"); k("Multi2", s.Color == 1 ? 0 : 1);
            if (s.Mode != Mode.MapFile) { b.Append("\r\n[SpawnLocations]\r\n"); k("Multi1", 0); k("Multi2", 1); }
            return b.ToString();
        }
        public void Prepare(Setup s)
        {
            string map = s.Mode == Mode.MapFile ? MapMaker.Overrides(File.ReadAllText(s.MapFile, Ini.Raw), s) : MapMaker.Build(s);
            File.WriteAllText(P("spawnmap.ini"), map, Ini.Raw); File.WriteAllText(P("spawn.ini"), SpawnIni(s), new UTF8Encoding(false));
            string cfg = P("RA2MD.INI"); if (!File.Exists(cfg)) { string f = Directory.GetFiles(Dir).FirstOrDefault(x => Path.GetFileName(x).ToLowerInvariant() == "ra2md.ini"); if (f != null) cfg = f; }
            Directory.CreateDirectory(P(Home)); if (File.Exists(cfg) && !File.Exists(P(Home, "RA2MD.INI.goc"))) File.Copy(cfg, P(Home, "RA2MD.INI.goc"));
            Ini o = Ini.Load(cfg); if (o.Get("Options", "QuickExit", "") != "yes") { o.Set("Options", "QuickExit", "yes"); o.Save(cfg); }                                      // Alt+F4 thoat ngay
        }
        public void Start(bool spawn)
        {
            bool unix = (int)Environment.OSVersion.Platform == 4;
            var i = new ProcessStartInfo(P("Syringe.exe"), "\"gamemd.exe\" " + (spawn ? "-SPAWN " : "") + "-win -LOG") { WorkingDirectory = Dir, UseShellExecute = !unix };
            Process.Start(i);
        }
        public static Process[] Running() { return Process.GetProcessesByName("gamemd"); }
        public static bool StopGame()
        {
            foreach (Process p in Running()) { try { p.Kill(); p.WaitForExit(5000); } catch (Exception) { } }
            return Running().Length == 0;
        }
        public string[] Snapshots() { string d = P("debug"); return Directory.Exists(d) ? Directory.GetDirectories(d, "snapshot-*").OrderBy(x => x).ToArray() : new string[0]; }

        static byte[] Get(string url, Action<int> progress)
        {
            ServicePointManager.SecurityProtocol = (SecurityProtocolType)3072;                                                          // TLS 1.2
            var q = WebRequest.Create(url); var hq = q as HttpWebRequest; if (hq != null) { hq.UserAgent = "ra2-test-client"; hq.Timeout = 30000; }
            using (var r = q.GetResponse()) using (var s = r.GetResponseStream())
            {
                var m = new MemoryStream(); var buf = new byte[65536]; int n; while ((n = s.Read(buf, 0, buf.Length)) > 0) { m.Write(buf, 0, n); if (progress != null) progress((int)(m.Length / 1024)); }
                return m.ToArray();
            }
        }
        static byte[] Read(ZipArchiveEntry e) { using (var s = e.Open()) { var m = new MemoryStream(); s.CopyTo(m); return m.ToArray(); } }

        // Tai ban moi nhat cua mod, chi thay file da doi. File cu duoc cat vao _mod_client/backup.
        public string Update(Action<string> say)
        {
            say("Đang tải mod..."); byte[] z = Get(ModZip, kb => say("Đang tải mod: " + kb + " KB")); string sha = Regex.Match(Encoding.ASCII.GetString(z, Math.Max(0, z.Length - 40), Math.Min(40, z.Length)), "^[0-9a-f]{40}$").Value;
            var want = new Dictionary<string, byte[]>(StringComparer.OrdinalIgnoreCase); byte[] sound = null;
            using (var a = new ZipArchive(new MemoryStream(z), ZipArchiveMode.Read))
                foreach (var e in a.Entries)
                {
                    if (e.Name.Length == 0) continue; string p = e.FullName.Substring(e.FullName.IndexOf('/') + 1); string[] d = p.Split('/');
                    if (d[0] == "assets" && d.Length == 3) want[e.Name] = Read(e);
                    else if (p == "mod/rulesmod.ini" || p == "mod/artmod.ini" || d[0] == "mod" && d.Length == 3 && d[1] == "dev") want[e.Name] = Read(e);
                    else if (p == "mod/soundmod.ini") sound = Read(e);
                    else if (p == "client/TestClient.bat") want[e.Name] = Read(e);
                    else if (d[0] == "client" && d.Length == 2) want[Home + "/" + e.Name] = Read(e);
                }
            if (!want.ContainsKey("rulesmod.ini") || want.Count < 50) throw new Exception("Gói tải về không giống mod (chỉ có " + want.Count + " file). Chưa thay gì.");
            if (sound != null && Has("soundmd.ini")) { Ini s = Ini.Load(P("soundmd.ini")); s.Merge(new Ini(Ini.Raw.GetString(sound)), false); want["soundmd.ini"] = Ini.Raw.GetBytes(s.ToString()); }
            if (want.ContainsKey("test.ini") && Has("test.ini")) { Ini s = Ini.Load(P("test.ini")); s.Merge(new Ini(Ini.Raw.GetString(want["test.ini"])), true); want["test.ini"] = Ini.Raw.GetBytes(s.ToString()); }     // giu phan rieng cua nguoi dung
            string list = P(Home, "files.txt"), back = P(Home, "backup", DateTime.Now.ToString("yyyyMMdd-HHmmss")); int changed = 0, added = 0, gone = 0;
            foreach (var w in want)
            {
                string t = P(w.Key); byte[] old = File.Exists(t) ? File.ReadAllBytes(t) : null; if (old != null && old.SequenceEqual(w.Value)) continue;
                if (old != null) { Keep(back, w.Key, t); changed++; } else added++;
                Directory.CreateDirectory(Path.GetDirectoryName(t)); File.WriteAllBytes(t, w.Value);
            }
            if (File.Exists(list)) foreach (string f in File.ReadAllLines(list)) if (f.Length > 0 && !want.ContainsKey(f) && !f.Contains("..") && File.Exists(P(f))) { Keep(back, f, P(f)); File.Delete(P(f)); gone++; }                  // chi xoa file do client tung cai
            File.WriteAllLines(list, want.Keys.Where(k => k != "soundmd.ini" && k != "test.ini").ToArray()); if (sha.Length > 0) File.WriteAllText(P(Home, "version.txt"), sha);
            return changed + added + gone == 0 ? "Mod đã là bản mới nhất." : "Đã cập nhật: " + changed + " file đổi, " + added + " file mới, " + gone + " file bỏ." + (want.ContainsKey(Home + "/TestClient.cs") && !SameClient() ? " Client có bản mới: đóng rồi mở lại TestClient.bat." : "");
        }
        bool SameClient() { string a = P(Home, "TestClient.cs"), b = P(Home, "built.txt"); return !File.Exists(b) || File.Exists(a) && File.ReadAllBytes(a).SequenceEqual(File.ReadAllBytes(b)); }
        static void Keep(string back, string name, string file) { string t = Path.Combine(back, name); Directory.CreateDirectory(Path.GetDirectoryName(t)); File.Copy(file, t, true); }

        // Lay CnCNet Spawner tu trang phat hanh chinh thuc, doi chieu ma SHA-256 neu GitHub cung cap
        public string InstallSpawner(Action<string> say)
        {
            say("Đang tìm bản CnCNet Spawner mới nhất..."); string j = Encoding.UTF8.GetString(Get(SpawnerApi, null)); string url = null, digest = "";
            foreach (Match m in Regex.Matches(j, "\"browser_download_url\"\\s*:\\s*\"([^\"]+/CnCNet-Spawner-v?[0-9][0-9.]*\\.zip)\"")) url = m.Groups[1].Value;
            if (url == null) throw new Exception("Không thấy file CnCNet-Spawner-<phiên bản>.zip trên trang phát hành.");
            int at = j.IndexOf(url, StringComparison.Ordinal), from = j.LastIndexOf("\"name\"", at, StringComparison.Ordinal); Match dg = Regex.Match(j.Substring(Math.Max(0, from), at - Math.Max(0, from)), "\"digest\"\\s*:\\s*\"sha256:([0-9a-f]{64})\""); if (dg.Success) digest = dg.Groups[1].Value;
            say("Đang tải " + url.Substring(url.LastIndexOf('/') + 1)); byte[] z = Get(url, null);
            if (digest.Length > 0) { string got = string.Concat(SHA256.Create().ComputeHash(z).Select(x => x.ToString("x2")).ToArray()); if (got != digest) throw new Exception("File tải về sai mã SHA-256, đã bỏ."); }
            using (var a = new ZipArchive(new MemoryStream(z), ZipArchiveMode.Read))
            {
                var dll = a.Entries.FirstOrDefault(e => e.Name.Equals(SpawnerDll, StringComparison.OrdinalIgnoreCase)); if (dll == null) throw new Exception("Trong gói không có " + SpawnerDll + ".");
                File.WriteAllBytes(P(SpawnerDll), Read(dll)); var lic = a.Entries.FirstOrDefault(e => e.Name == "LICENSE.md"); Directory.CreateDirectory(P(Home)); if (lic != null) File.WriteAllBytes(P(Home, "CnCNet-Spawner-LICENSE.md"), Read(lic));
            }
            return "Đã cài CnCNet Spawner " + Regex.Match(url, "download/([^/]+)/").Groups[1].Value + ".";
        }

        // Gom log, anh chup va cau hinh thanh mot ZIP; an ten tai khoan Windows, khong kem file .dmp
        public string Report(string note)
        {
            string dir = P(Home, "bao_loi"); Directory.CreateDirectory(dir); string file = Path.Combine(dir, "bao-loi-" + DateTime.Now.ToString("yyyyMMdd-HHmmss") + ".zip"); string user = Environment.UserName;
            using (var fs = File.Create(file)) using (var z = new ZipArchive(fs, ZipArchiveMode.Create))
            {
                Action<string, byte[]> put = (n, b) => { using (var o = z.CreateEntry(n).Open()) o.Write(b, 0, b.Length); };
                Action<string, string> text = (n, p) => { try { using (var r = new FileStream(p, FileMode.Open, FileAccess.Read, FileShare.ReadWrite)) { var m = new MemoryStream(); r.CopyTo(m); string t = Ini.Raw.GetString(m.ToArray()); if (user.Length > 2) t = Regex.Replace(t, Regex.Escape(user), "USER", RegexOptions.IgnoreCase); put(n, Ini.Raw.GetBytes(t)); } } catch (IOException) { } };
                var info = new StringBuilder("Mô tả: " + note + "\r\nMod: " + (Commit.Length > 0 ? Commit : "không rõ") + "\r\n");
                foreach (string f in new[] { "gamemd.exe", "Syringe.exe", "Ares.dll", "Phobos.dll", SpawnerDll }) info.Append(f + ": " + (Has(f) ? new FileInfo(P(f)).Length + " byte, bản " + FileVersionInfo.GetVersionInfo(P(f)).FileVersion : "KHÔNG CÓ") + "\r\n");
                put("thong_tin.txt", new UTF8Encoding(true).GetPreamble().Concat(Encoding.UTF8.GetBytes(info.ToString())).ToArray());
                string dbg = P("debug"); if (Directory.Exists(dbg)) foreach (string f in Directory.GetFiles(dbg, "*.log").OrderByDescending(File.GetLastWriteTime).Take(2)) text("log/" + Path.GetFileName(f), f);
                foreach (string f in new[] { "syringe.log", "spawn.ini", "debug.log", "except.txt" }) if (Has(f)) text(f, P(f));
                string last = Snapshots().LastOrDefault(); if (last != null) foreach (string f in Directory.GetFiles(last)) { string e = Path.GetExtension(f).ToLowerInvariant(); if (e == ".txt" || e == ".log") text("crash/" + Path.GetFileName(f), f); }
                var shots = Directory.GetFiles(Dir).Where(f => Path.GetFileName(f).StartsWith("SCRN", StringComparison.OrdinalIgnoreCase)).OrderByDescending(File.GetLastWriteTime).Take(4);
                foreach (string f in shots)
                {
                    try { using (var b = new Bitmap(f)) { var m = new MemoryStream(); b.Save(m, System.Drawing.Imaging.ImageFormat.Png); put("anh/" + Path.GetFileNameWithoutExtension(f) + ".png", m.ToArray()); } }
                    catch (Exception) { try { put("anh/" + Path.GetFileName(f), File.ReadAllBytes(f)); } catch (IOException) { } }
                }
            }
            return file;
        }
    }

    // ---------------------------------------------------------------- Giao dien
    static class Ui
    {
        public static readonly Color Bg = Color.FromArgb(18, 22, 29), Panel = Color.FromArgb(28, 34, 44), Line = Color.FromArgb(58, 70, 88), Text = Color.FromArgb(230, 235, 242), Dim = Color.FromArgb(150, 163, 182), Blue = Color.FromArgb(46, 108, 214), Green = Color.FromArgb(78, 190, 110), Amber = Color.FromArgb(240, 178, 60), Field = Color.FromArgb(40, 48, 61);
        public static readonly Font F = new Font("Segoe UI", 9f), B = new Font("Segoe UI", 9f, FontStyle.Bold), H = new Font("Segoe UI", 11f, FontStyle.Bold), Big = new Font("Segoe UI", 15f, FontStyle.Bold);
        public static Label Label(Control p, string t, int x, int y, int w, Font f, Color c) { var l = new Label { Text = t, Left = x, Top = y, Width = w, Height = f.Height + 6, Font = f, ForeColor = c, BackColor = Color.Transparent }; p.Controls.Add(l); return l; }
        public static Button Button(Control p, string t, int x, int y, int w, int h, Color c, EventHandler e)
        {
            var b = new Button { Text = t, Left = x, Top = y, Width = w, Height = h, FlatStyle = FlatStyle.Flat, BackColor = c, ForeColor = Text, Font = B, UseVisualStyleBackColor = false }; b.FlatAppearance.BorderColor = Line; b.FlatAppearance.BorderSize = 1; b.Click += e; p.Controls.Add(b); return b;
        }
        public static ComboBox Combo(Control p, int x, int y, int w, string[] items, int sel) { var c = new ComboBox { Left = x, Top = y, Width = w, DropDownStyle = ComboBoxStyle.DropDownList, FlatStyle = FlatStyle.Flat, BackColor = Field, ForeColor = Text, Font = F }; c.Items.AddRange(items); c.SelectedIndex = sel; p.Controls.Add(c); return c; }
        public static CheckBox Check(Control p, string t, int x, int y, int w, bool on) { var c = new CheckBox { Text = t, Left = x, Top = y, Width = w, Height = 23, Checked = on, Font = F, ForeColor = Text, BackColor = Color.Transparent }; p.Controls.Add(c); return c; }
        public static Panel Box(Control p, string title, int x, int y, int w, int h)
        {
            var b = new Panel { Left = x, Top = y, Width = w, Height = h, BackColor = Panel }; b.Paint += (s, e) => { using (var q = new Pen(Line)) e.Graphics.DrawRectangle(q, 0, 0, b.Width - 1, b.Height - 1); using (var q = new SolidBrush(Blue)) e.Graphics.FillRectangle(q, 0, 0, 4, 34); };
            Label(b, title, 14, 7, w - 28, H, Text); p.Controls.Add(b); return b;
        }
    }

    class MainForm : Form
    {
        static readonly string[] Sides = { "Mỹ (America)", "Hàn Quốc", "Pháp", "Đức", "Anh", "Libya", "Iraq", "Cuba", "Nga", "Yuri" }, Colors = { "Vàng", "Đỏ", "Xanh dương", "Xanh lá", "Cam", "Xanh trời", "Tím", "Hồng" };
        static readonly int[] Money = { 10000, 30000, 100000, 500000 }, Hp = { 256, 110, 50 };
        readonly Game game; readonly Units units; readonly Dictionary<string, Control> inputs = new Dictionary<string, Control>(); readonly RadioButton[] modes = new RadioButton[3];
        ComboBox side, color, money, speed, enemy, enemySide, rank, health; CheckBox fast, fight; TextBox mapPath, note; Label status, checks; Button play, update, spawner; Panel own, foe, info; Label infoText; readonly List<Control> rangeOnly = new List<Control>(); bool was, waiting; int crashes; DateTime started; readonly System.Windows.Forms.Timer timer = new System.Windows.Forms.Timer { Interval = 1000 };

        public MainForm(Game g)
        {
            game = g; units = new Units(g.P(Game.Home, "units.ini")); Text = "US Mod Test Client"; ClientSize = new Size(1100, 712); FormBorderStyle = FormBorderStyle.FixedSingle; MaximizeBox = false; BackColor = Ui.Bg; ForeColor = Ui.Text; Font = Ui.F; AutoScaleMode = AutoScaleMode.None; StartPosition = FormStartPosition.CenterScreen;
            Header(); Left_(); Range(); Footer(); Load_(); Sync(); Checks(); crashes = game.Snapshots().Length; timer.Tick += (s, e) => Watch(); timer.Start(); FormClosing += (s, e) => Save_();
        }
        void Header()
        {
            Image art = null; try { string f = game.P(Game.Home, "banner.png"); if (File.Exists(f)) art = Image.FromStream(new MemoryStream(File.ReadAllBytes(f))); } catch (ArgumentException) { }
            var p = new Panel { Left = 0, Top = 0, Width = 1100, Height = 84, BackColor = Ui.Panel }; Controls.Add(p);
            p.Paint += (s, e) =>
            {
                using (var b = new LinearGradientBrush(new Rectangle(0, 0, 1100, 84), Color.FromArgb(38, 52, 76), Ui.Panel, 0f)) e.Graphics.FillRectangle(b, 0, 0, 1100, 84);
                if (art != null) e.Graphics.DrawImage(art, 1100 - art.Width - 14, 84 - art.Height, art.Width, art.Height); using (var q = new SolidBrush(Ui.Blue)) e.Graphics.FillRectangle(q, 0, 81, 1100, 3);
            };
            Ui.Label(p, "US MOD TEST CLIENT", 20, 12, 420, Ui.Big, Ui.Text); Ui.Label(p, "Chọn bên ngoài, bấm một nút là vào thẳng trận", 21, 46, 460, Ui.F, Ui.Dim);
        }
        void Left_()
        {
            var a = Ui.Box(this, "Chế độ", 14, 98, 300, 158); string[] n = { "Thao trường: đặt sẵn nhà, quân, bia", "Skirmish: đánh AI trên map phẳng", "Map có sẵn (.map, .yrm, .mpr)" };
            for (int i = 0; i < 3; i++) { var r = new RadioButton { Text = n[i], Left = 16, Top = 40 + i * 26, Width = 274, Height = 24, Checked = i == 0, Font = Ui.F, ForeColor = Ui.Text }; r.CheckedChanged += (s, e) => Sync(); a.Controls.Add(r); modes[i] = r; }
            mapPath = new TextBox { Left = 16, Top = 122, Width = 190, BackColor = Ui.Field, ForeColor = Ui.Text, BorderStyle = BorderStyle.FixedSingle, ReadOnly = true, Font = Ui.F }; a.Controls.Add(mapPath);
            Ui.Button(a, "Chọn...", 212, 120, 74, 26, Ui.Field, (s, e) => { using (var d = new OpenFileDialog { Filter = "Bản đồ RA2/YR|*.map;*.yrm;*.mpr", InitialDirectory = game.Dir }) if (d.ShowDialog() == DialogResult.OK) { mapPath.Text = d.FileName; modes[2].Checked = true; } });
            var b = Ui.Box(this, "Cài đặt trận", 14, 268, 300, 320); int y = 42; Func<string, string[], int, ComboBox> row = (t, v, d) => { var l = Ui.Label(b, t, 16, y + 3, 100, Ui.F, Ui.Dim); var c = Ui.Combo(b, 118, y, 168, v, d); y += 30; if (t == "Cấp quân mình" || t == "Máu") rangeOnly.AddRange(new Control[] { l, c }); return c; };
            side = row("Phe mình", Sides, 0); color = row("Màu", Colors, 2); money = row("Tiền", new[] { "10.000", "30.000", "100.000", "500.000" }, 2); speed = row("Tốc độ", new[] { "Nhanh nhất", "Nhanh hơn", "Nhanh", "Vừa", "Chậm", "Chậm hơn", "Chậm nhất" }, 2);
            enemy = row("Địch", new[] { "Đứng yên", "AI dễ", "AI vừa", "AI khó" }, 0); enemySide = row("Phe địch", Sides, 8); rank = row("Cấp quân mình", new[] { "Lính mới", "Veteran", "Elite" }, 0); health = row("Máu", new[] { "Đầy", "Hư hại (vàng)", "Nguy kịch (đỏ)" }, 0);
            fast = Ui.Check(b, "Xây nhanh", 16, y + 4, 110, true); fight = Ui.Check(b, "Bia bắn trả", 140, y + 4, 140, false); rangeOnly.Add(fight);
        }
        void Group(Panel p, string g, string title, int x, int y, int w, bool tick)
        {
            Ui.Label(p, title, x, y, w - 124, Ui.B, Ui.Amber); var all = new Label { Text = "chọn hết / bỏ", Left = x + w - 122, Top = y + 1, Width = 120, Height = 20, ForeColor = Ui.Dim, Cursor = Cursors.Hand, Font = Ui.F, TextAlign = ContentAlignment.TopRight }; p.Controls.Add(all); y += 26; var mine = new List<Control>();
            foreach (Item i in units.G[g])
            {
                Control c; if (tick) c = Ui.Check(p, i.Name, x, y, w - 4, i.Count > 0);
                else { Ui.Label(p, i.Name, x, y + 3, w - 62, Ui.F, Ui.Text); var nu = new NumericUpDown { Left = x + w - 56, Top = y, Width = 52, Minimum = 0, Maximum = 10, Value = i.Count, BackColor = Ui.Field, ForeColor = Ui.Text, BorderStyle = BorderStyle.FixedSingle, Font = Ui.F, Tag = i.Count }; p.Controls.Add(nu); c = nu; }
                inputs[g + "." + i.Id] = c; mine.Add(c); y += tick ? 23 : 27;
            }
            all.Click += (s, e) => { bool on = !mine.Any(c => c is CheckBox ? ((CheckBox)c).Checked : ((NumericUpDown)c).Value > 0); foreach (Control c in mine) if (c is CheckBox) ((CheckBox)c).Checked = on; else ((NumericUpDown)c).Value = on ? Math.Max(1, (int)c.Tag) : 0; };
        }
        void Range()
        {
            own = Ui.Box(this, "Quân mình", 326, 98, 500, 490); Group(own, "Buildings", "CÔNG TRÌNH", 16, 42, 215, true); Group(own, "Infantry", "BỘ BINH", 258, 42, 226, false); Group(own, "Vehicles", "XE", 258, 216, 226, false);
            foe = Ui.Box(this, "Bia tập bắn", 838, 98, 248, 490); Group(foe, "TargetInfantry", "BỘ BINH", 16, 42, 218, false); Group(foe, "TargetVehicles", "XE, MÁY BAY", 16, 188, 218, false); Group(foe, "TargetBuildings", "CÔNG TRÌNH", 16, 360, 218, true);
            info = Ui.Box(this, "", 326, 98, 760, 490); infoText = Ui.Label(info, "", 30, 60, 700, Ui.F, Ui.Text); infoText.Height = 380; rangeOnly.Add(own); rangeOnly.Add(foe);
            int y = 348; Ui.Label(own, "TRONG TRẬN", 16, y, 200, Ui.B, Ui.Amber);
            foreach (string t in new[] { "F-22: xây tại Air Force Command.", "Thêm quân: nút US Base, US Army,", "Target Dummies ở thanh bên." }) Ui.Label(own, t, 16, y += 24, 236, Ui.F, Ui.Dim);
        }
        void Footer()
        {
            play = Ui.Button(this, "VÀO TRẬN", 14, 600, 300, 58, Ui.Blue, (s, e) => Play()); play.Font = Ui.Big;
            Ui.Button(this, "Đóng game", 326, 600, 116, 58, Ui.Field, (s, e) => { if (Game.Running().Length == 0) Say("Game không chạy.", Ui.Dim); else if (!Game.StopGame()) Say("Windows không cho đóng game. Hãy đóng bằng tay, hoặc mở client bằng quyền quản trị.", Ui.Amber); });
            Ui.Button(this, "Mở menu game", 450, 600, 124, 58, Ui.Field, (s, e) => Try(() => { game.Start(false); Say("Đang mở game theo cách thường.", Ui.Dim); }));
            update = Ui.Button(this, "Cập nhật mod", 582, 600, 122, 58, Ui.Field, (s, e) => Work(() => game.Update(SayAsync)));
            spawner = Ui.Button(this, "Cài Spawner", 712, 600, 114, 58, Ui.Field, (s, e) => Work(() => { try { return game.InstallSpawner(SayAsync); } catch (Exception x) { throw new Exception(x.Message + " Có thể tải tay ở github.com/CnCNet/yrpp-spawner/releases."); } }));
            note = new TextBox { Left = 838, Top = 600, Width = 248, Height = 27, BackColor = Ui.Field, ForeColor = Ui.Text, BorderStyle = BorderStyle.FixedSingle, Font = Ui.F }; Controls.Add(note); Ui.Button(this, "Gói báo lỗi (ghi mô tả ở trên)", 838, 629, 248, 29, Ui.Field, (s, e) => MakeReport());
            status = Ui.Label(this, "Sẵn sàng.", 14, 666, 810, Ui.B, Ui.Text); checks = Ui.Label(this, "", 14, 688, 1070, Ui.F, Ui.Dim);
        }
        void Say(string t, Color c) { status.ForeColor = c; status.Text = t; }
        void SayAsync(string t) { BeginInvoke((Action)(() => Say(t, Ui.Amber))); }
        void Try(Action a) { try { a(); } catch (Exception e) { Say("Lỗi: " + e.Message, Ui.Amber); } }
        void Work(Func<string> f)
        {
            if (Game.Running().Length > 0) { Say("Hãy đóng game trước rồi làm lại.", Ui.Amber); return; }
            update.Enabled = spawner.Enabled = play.Enabled = false; new Thread(() => { string r; Color c = Ui.Green; try { r = f(); } catch (Exception e) { r = "Lỗi: " + e.Message; c = Ui.Amber; } try { BeginInvoke((Action)(() => { Say(r, c); update.Enabled = spawner.Enabled = play.Enabled = true; Checks(); })); } catch (InvalidOperationException) { } }) { IsBackground = true }.Start();
        }
        void Checks()
        {
            var sb = new StringBuilder(); foreach (string f in new[] { "gamemd.exe", "Syringe.exe", "Ares.dll", "Phobos.dll", Game.SpawnerDll }) sb.Append((game.Has(f) ? "✓ " : "✗ THIẾU ") + f + "     ");
            string v = game.Commit; sb.Append(v.Length > 7 ? "Mod: " + v.Substring(0, 7) : "Mod: chưa cập nhật qua client"); checks.Text = sb.ToString(); spawner.BackColor = game.Has(Game.SpawnerDll) ? Ui.Field : Color.FromArgb(150, 96, 20);
            if (!game.Has(Game.SpawnerDll)) Say("Lần đầu dùng: bấm Cài Spawner để vào trận không cần menu.", Ui.Amber);
        }
        void Sync()
        {
            if (info == null) return; bool r = modes[0].Checked; foreach (Control c in rangeOnly) c.Visible = r; info.Visible = !r;
            string tail = "\n\nPhe, màu, tiền, tốc độ, mức AI lấy ở cột bên trái." + "\nĐịch để \"Đứng yên\" thì AI không xây, không tấn công." + "\nXây nhanh có tác dụng cho cả hai bên." + "\n\nTrong trận, thanh bên có sẵn các nút Cheat, US Base, US Army, Target Dummies.";
            infoText.Text = (modes[1].Checked ? "SKIRMISH TRÊN MAP PHẲNG\n\nHai bên bắt đầu từ MCV, map 110 x 110, có 6 bãi quặng.\nDùng để thử thứ tự xây, tốc độ kiếm tiền và cân bằng với AI." : "MAP CÓ SẴN\n\nChọn file .map, .yrm hoặc .mpr ở ô bên trái. File gốc không bị sửa, client chỉ dùng bản sao.\nTrận có 1 người chơi và 1 AI.") + tail;
        }
        public Setup Read()
        {
            var s = new Setup { Mode = modes[0].Checked ? Mode.Range : modes[1].Checked ? Mode.Skirmish : Mode.MapFile, MapFile = mapPath.Text, Side = side.SelectedIndex, Color = color.SelectedIndex, Credits = Money[money.SelectedIndex], Speed = speed.SelectedIndex, Enemy = enemy.SelectedIndex, EnemySide = enemySide.SelectedIndex, Rank = rank.SelectedIndex * 100, Health = Hp[health.SelectedIndex], FastBuild = fast.Checked, FightBack = fight.Checked, Seed = new Random().Next(1, int.MaxValue) };
            foreach (var g in units.G) s.Pick[g.Key] = g.Value.Select(i => { Control c = inputs[g.Key + "." + i.Id]; return new Item { Id = i.Id, Name = i.Name, W = i.W, H = i.H, Count = c is CheckBox ? (((CheckBox)c).Checked ? 1 : 0) : (int)((NumericUpDown)c).Value }; }).ToList();
            return s;
        }
        void Play()
        {
            foreach (string f in new[] { "gamemd.exe", "Syringe.exe", Game.SpawnerDll }) if (!game.Has(f)) { Say("Thiếu " + f + "." + (f == Game.SpawnerDll ? " Bấm Cài Spawner trước." : ""), Ui.Amber); return; }
            Setup s = Read(); if (s.Mode == Mode.MapFile && !File.Exists(s.MapFile)) { Say("Chưa chọn file bản đồ.", Ui.Amber); return; }
            if (!Game.StopGame()) { Say("Không đóng được trận cũ. Hãy đóng bằng tay rồi bấm lại.", Ui.Amber); return; }
            Try(() => { Save_(); game.Prepare(s); crashes = game.Snapshots().Length; started = DateTime.Now; waiting = true; game.Start(true); Say("Đang vào trận. Muốn thoát nhanh: Alt+F4, cửa sổ này vẫn giữ nguyên lựa chọn.", Ui.Green); });
        }
        void MakeReport() { Try(() => { string f = game.Report(note.Text); Say("Đã tạo " + Path.GetFileName(f) + ". Gửi file này kèm một câu mô tả.", Ui.Green); if ((int)Environment.OSVersion.Platform != 4) Process.Start("explorer.exe", "/select,\"" + f + "\""); }); }
        void Watch()
        {
            bool on = Game.Running().Length > 0; play.Text = on ? "VÀO TRẬN MỚI" : "VÀO TRẬN";
            if (was && !on) { int n = game.Snapshots().Length; if (n > crashes) Say("Game vừa văng và có log. Ghi mô tả rồi bấm Gói báo lỗi.", Ui.Amber); else Say("Đã thoát trận sau " + (int)(DateTime.Now - started).TotalSeconds + " giây. Sẵn sàng cho trận tiếp.", Ui.Text); crashes = n; }
            if (waiting && on) waiting = false; if (waiting && (DateTime.Now - started).TotalSeconds > 25) { waiting = false; Say("Game chưa lên sau 25 giây. Bấm Gói báo lỗi để gửi syringe.log.", Ui.Amber); }
            was = on;
        }
        string Cfg { get { return game.P(Game.Home, "settings.ini"); } }
        IEnumerable<KeyValuePair<string, ComboBox>> Combos() { return new[] { "side", "color", "money", "speed", "enemy", "enemySide", "rank", "health" }.Zip(new[] { side, color, money, speed, enemy, enemySide, rank, health }, (a, b) => new KeyValuePair<string, ComboBox>(a, b)); }
        void Save_()
        {
            try
            {
                var i = new Ini(""); foreach (var c in Combos()) i.Set("Match", c.Key, c.Value.SelectedIndex.ToString()); i.Set("Match", "fast", fast.Checked ? "1" : "0"); i.Set("Match", "fight", fight.Checked ? "1" : "0"); i.Set("Match", "mode", modes[0].Checked ? "0" : modes[1].Checked ? "1" : "2");
                foreach (var c in inputs) i.Set("Pick", c.Key, c.Value is CheckBox ? (((CheckBox)c.Value).Checked ? "1" : "0") : ((NumericUpDown)c.Value).Value.ToString()); File.WriteAllText(Cfg, i.ToString()); File.WriteAllText(game.P(Game.Home, "last_map.txt"), mapPath.Text, Encoding.UTF8);
            }
            catch (IOException) { } catch (UnauthorizedAccessException) { }
        }
        void Load_()
        {
            Ini i = Ini.Load(Cfg); int n; Func<string, string, int> g = (s, k) => int.TryParse(i.Get(s, k, ""), out n) ? n : -1;
            foreach (var c in Combos()) { int v = g("Match", c.Key); if (v >= 0 && v < c.Value.Items.Count) c.Value.SelectedIndex = v; } if (g("Match", "fast") >= 0) { fast.Checked = g("Match", "fast") == 1; fight.Checked = g("Match", "fight") == 1; }
            int m = g("Match", "mode"); if (m >= 0 && m < 3) modes[m].Checked = true; string lm = game.P(Game.Home, "last_map.txt"); if (File.Exists(lm)) mapPath.Text = File.ReadAllText(lm).Trim();
            foreach (var c in inputs) { int v = g("Pick", c.Key); if (v < 0) continue; if (c.Value is CheckBox) ((CheckBox)c.Value).Checked = v == 1; else ((NumericUpDown)c.Value).Value = Math.Min(10, v); }
        }
    }

    static class Program
    {
        [STAThread]
        static int Main(string[] a)
        {
            string dir = Path.GetDirectoryName(Path.GetDirectoryName(Path.GetFullPath(System.Reflection.Assembly.GetExecutingAssembly().Location))); var g = new Game(dir);
            if (a.Length > 0)                                                                                                         // dung cho kiem thu tu dong
            {
                try
                {
                    if (a[0] == "--update") Console.WriteLine(g.Update(x => { })); else if (a[0] == "--spawner") Console.WriteLine(g.InstallSpawner(x => { })); else if (a[0] == "--report") Console.WriteLine(g.Report(a.Length > 1 ? a[1] : ""));
                    else if (a[0] == "--prepare") { var s = new Setup { Seed = 1, Pick = new Units(g.P(Game.Home, "units.ini")).G }; if (a.Length > 1) s.Mode = (Mode)Enum.Parse(typeof(Mode), a[1]); if (a.Length > 2) s.MapFile = a[2]; if (a.Length > 3) foreach (var p in s.Pick.Values) foreach (Item i in p) i.Count = i.H > 1 || i.W > 1 || p == s.Pick["TargetBuildings"] ? 1 : int.Parse(a[3]); g.Prepare(s); }
                    return 0;
                }
                catch (Exception e) { Console.Error.WriteLine(e); return 1; }
            }
            Application.EnableVisualStyles(); Application.SetCompatibleTextRenderingDefault(false);
            try { Application.Run(new MainForm(g)); return 0; } catch (Exception e) { MessageBox.Show(e.ToString(), "US Mod Test Client"); return 1; }
        }
    }
}
