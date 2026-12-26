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
using System.Runtime.InteropServices;
using System.Security.Cryptography;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading;
using System.Windows.Forms;

namespace RA2TestClient
{
    // ---------------------------------------------------------------- MIX khong ma hoa, co danh sach ten: cung dinh dang voi tools/pack_mod.py
    static class Mix
    {
        const string Lmd = "local mix database.dat";
        static int Id(string name)
        {
            string n = name.ToUpperInvariant(); int a = n.Length & ~3, k = n.Length & 3; if (k > 0) n += (char)k + new string(n[a], 3 - k);
            uint c = 0xFFFFFFFF; foreach (char ch in n) { c ^= (byte)ch; for (int i = 0; i < 8; i++) c = (c & 1) != 0 ? c >> 1 ^ 0xEDB88320 : c >> 1; } return (int)~c;
        }
        public static Dictionary<string, byte[]> Read(byte[] b)
        {
            int n = BitConverter.ToUInt16(b, 4), at = 10 + 12 * n; if ((BitConverter.ToInt32(b, 0) & 0x20000) != 0 || at + (long)BitConverter.ToUInt32(b, 6) > b.Length) throw new Exception("MIX?");
            var raw = new Dictionary<int, byte[]>(); for (int i = 0; i < n; i++) { int o = 10 + 12 * i; var v = new byte[BitConverter.ToInt32(b, o + 8)]; Buffer.BlockCopy(b, at + BitConverter.ToInt32(b, o + 4), v, 0, v.Length); raw[BitConverter.ToInt32(b, o)] = v; }
            byte[] db = raw[Id(Lmd)]; var r = new Dictionary<string, byte[]>(StringComparer.OrdinalIgnoreCase);
            foreach (string x in Encoding.ASCII.GetString(db, 52, db.Length - 52).Split('\0')) if (x.Length > 0 && x != Lmd) r[x] = raw[Id(x)];
            if (r.Count != n - 1) throw new Exception("MIX?"); return r;
        }
        public static byte[] Build(Dictionary<string, byte[]> f)
        {
            byte[] names = Encoding.ASCII.GetBytes(string.Concat(f.Keys.Select(x => x.ToLowerInvariant()).OrderBy(x => x, StringComparer.Ordinal).Concat(new[] { Lmd }).Select(x => x + "\0"))); var db = new MemoryStream();
            var w = new BinaryWriter(db); w.Write(Encoding.ASCII.GetBytes("XCC by Olaf van der Spek")); w.Write(new byte[] { 0x1a, 4, 0x17, 0x27, 0x10, 0x19, 0x80, 0 }); foreach (int v in new[] { 52 + names.Length, 0, 0, 5, f.Count + 1 }) w.Write(v); w.Write(names);
            var all = new SortedDictionary<int, byte[]>(); foreach (var e in f) all.Add(Id(e.Key), e.Value); all.Add(Id(Lmd), db.ToArray());
            var o = new MemoryStream(); w = new BinaryWriter(o); w.Write(0); w.Write((ushort)all.Count); w.Write(all.Values.Sum(v => v.Length)); int at = 0; foreach (var e in all) { w.Write(e.Key); w.Write(at); w.Write(e.Value.Length); at += e.Value.Length; }
            foreach (var e in all) w.Write(e.Value); return o.ToArray();
        }
    }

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

    // Hai ngon ngu: moi cau hien ra viet kem ban tieng Anh ngay canh. tests/test_client.py kiem tra khong sot cau nao.
    static class L { public static bool En; public static string S(string vi, string en, params object[] a) { string t = En ? en : vi; return a.Length == 0 ? t : string.Format(t, a); } }

    enum Mode { Range, Skirmish, MapFile }

    class Setup
    {
        public Mode Mode = Mode.Range; public string MapFile = "";
        public int Side = 0, Color = 2, Credits = 100000, Speed = 1, Enemy = 0, EnemySide = 8, Rank = 0, Health = 256, Seed = 0;
        public bool FastBuild = true, FightBack = false; public Video Video = null;
        public Dictionary<string, List<Item>> Pick = new Dictionary<string, List<Item>>();
        public static readonly int[] SideIds = { 0, 3, 1, 8, 5, 7, 9 }; public const int Europe = 3;                                  // so thu tu nuoc trong rulesmd; moi khoi mot nuoc dai dien, Phap Anh Iraq bi an
        public string Sec(string g) { return Side == Europe && !g.StartsWith("Target") ? "EU." + g : g; }
        public List<Item> Of(string n) { string g = Sec(n); return Pick.ContainsKey(g) ? Pick[g].Where(i => i.Count > 0).ToList() : new List<Item>(); }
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
                Troops(un, inf, used, me, Expand(s.Of("Vehicles")), Expand(s.Of("Infantry")), 62, 100, new[] { 80, 82, 78, 72, 70, 68 }, new[] { 76, 74 }, "0", s.Rank, s.Health, "Guard");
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

    // ---------------------------------------------------------------- Man hinh
    // Mode 0 toan man hinh, 1 cua so khong vien phu kin, 2 cua so co vien. Zoom 0 to, 1 vua, 2 nho (net nhat), 3 giu do phan giai trong RA2MD.INI
    class Video
    {
        public int Mode = 0, Zoom = 1;
        [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Ansi)]
        struct DevMode
        {
            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string Device; public ushort Spec, Driver, Size, Extra; public uint Fields; public int X, Y; public uint Turn, Fixed; public short Color, Duplex, YRes, TT, Collate;
            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string Form; public ushort Log; public uint Bits, W, H, Flags, Hz, A, B, C, D, E, F, G, I;
        }
        [DllImport("user32.dll", CharSet = CharSet.Ansi)] static extern bool EnumDisplaySettingsA(string dev, int n, ref DevMode m);
        static Size Mode_(int n) { var m = new DevMode(); m.Size = (ushort)Marshal.SizeOf(typeof(DevMode)); return EnumDisplaySettingsA(null, n, ref m) ? new Size((int)m.W, (int)m.H) : Size.Empty; }
        static readonly int[] Tall = { 768, 900, 1080 };

        // desk: co that cua man hinh; seen: co ma ung dung cu nhin thay (Windows phong to 125% thi nho hon); work: vung tru thanh tac vu; modes: cac do phan giai man hinh ho tro
        public static Size Pick(int mode, int zoom, Size desk, Size seen, Size work, List<Size> modes)
        {
            if (mode == 1) return seen;
            int tall = Tall[zoom]; Size s = mode == 2 ? seen : desk; double r = (double)s.Width / s.Height;
            if (mode == 2) { int h = Math.Min(tall, Math.Min(work.Height - 40, (int)((work.Width - 16) / r))); return new Size((int)(h * r) & ~7, h & ~1); }
            var ok = modes.Where(m => m.Width >= 1024 && m.Height >= 600 && m.Width <= 2048 && m.Height <= desk.Height && Math.Abs((double)m.Width / m.Height - r) < .03).ToList(); return ok.Count == 0 ? desk : ok.OrderBy(m => Math.Abs(m.Height - tall)).ThenByDescending(m => m.Height).First();
        }
        public Size Want()
        {
            string t = Environment.GetEnvironmentVariable("RA2TC_SCREEN"); Size desk, seen, work; var modes = new List<Size>();                 // bien moi truong nay chi de kiem thu: "that;nhin thay;vung lam viec;che do,che do"
            if (!string.IsNullOrEmpty(t)) { Func<string, Size> z = q => { var v = q.Split('x'); return new Size(int.Parse(v[0]), int.Parse(v[1])); }; var a = t.Split(';'); desk = z(a[0]); seen = z(a[1]); work = z(a[2]); modes = a[3].Split(',').Select(z).ToList(); }
            else
            {
                seen = Screen.PrimaryScreen.Bounds.Size; work = Screen.PrimaryScreen.WorkingArea.Size; desk = seen;
                try { Size d = Mode_(-1); if (!d.IsEmpty) desk = d; for (int i = 0; i < 500; i++) { Size m = Mode_(i); if (m.IsEmpty) break; if (!modes.Contains(m)) modes.Add(m); } } catch (DllNotFoundException) { } catch (EntryPointNotFoundException) { }
            }
            return Pick(Mode, Zoom, desk, seen, work, modes);
        }
        public void Write(Ini o)
        {
            o.Set("Video", "Video.Windowed", Mode == 0 ? "no" : "yes"); o.Set("Video", "NoWindowFrame", Mode == 1 ? "yes" : "no");      // hai the cua CnCNet Spawner
            if (Zoom == 3 && Mode != 1) return; Size s = Want(); o.Set("Video", "ScreenWidth", s.Width.ToString()); o.Set("Video", "ScreenHeight", s.Height.ToString());
        }
    }

    // ---------------------------------------------------------------- Moi viec dung toi thu muc game
    class Game
    {
        public const string Home = "_mod_client", SpawnerDll = "CnCNet-Spawner.dll";
        static string Env(string k, string d) { string v = Environment.GetEnvironmentVariable(k); return string.IsNullOrEmpty(v) ? d : v; }
        static readonly string ModZip = Env("RA2TC_MOD", "https://codeload.github.com/RulerVN2/ra2-yr-mod/zip/refs/heads/main");
        // Ghim ban 0.0.0.17. Ban 0.0.0.18 moc vao lenh CALL o 004F11DC (hop thoai Options); Syringe 0.7.3 chep lenh do sang cho khac ma khong sua dia chi, nen bam Esc la vang.
        static readonly string SpawnerPin = Env("RA2TC_SPAWNER_PIN", "https://github.com/CnCNet/yrpp-spawner/releases/download/v0.0.0.17/CnCNet-Spawner-v0.0.0.17.zip|41b61d590fc48c28924f0d3b8a5655f78fb7ee9efa4a02b0061f2b99acc99f1c");
        static readonly string[] SpawnerBad = { "0.0.0.18" };
        public readonly string Dir;
        public Game(string dir) { Dir = dir; }
        public string P(params string[] a) { return a.Aggregate(Dir, Path.Combine); }
        public bool Has(string f) { return File.Exists(P(f)); }
        string VersionOf(string f) { return Has(f) ? (FileVersionInfo.GetVersionInfo(P(f)).FileVersion ?? "").Replace(" ", "").Replace(',', '.') : ""; }
        // SyringeEx (0.1.x) sua duoc dia chi lenh CALL nen khong can doi
        public bool SpawnerCrashes { get { return SpawnerBad.Contains(VersionOf(SpawnerDll)) && VersionOf("Syringe.exe").StartsWith("0.7."); } }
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
            Options(s.Video);
        }
        // cai dat cua game: thoat nhanh va man hinh. Ban goc cat o _mod_client\RA2MD.INI.goc
        public void Options(Video v)
        {
            string cfg = P("RA2MD.INI"); if (!File.Exists(cfg)) { string f = Directory.GetFiles(Dir).FirstOrDefault(x => Path.GetFileName(x).ToLowerInvariant() == "ra2md.ini"); if (f != null) cfg = f; }
            Directory.CreateDirectory(P(Home)); if (File.Exists(cfg) && !File.Exists(P(Home, "RA2MD.INI.goc"))) File.Copy(cfg, P(Home, "RA2MD.INI.goc"));
            Ini o = Ini.Load(cfg); string was = o.ToString(); o.Set("Options", "QuickExit", "yes"); if (v != null) v.Write(o); if (o.ToString() != was) o.Save(cfg);                                      // Alt+F4 thoat ngay
        }
        public void Start(bool spawn, bool window)
        {
            bool unix = (int)Environment.OSVersion.Platform == 4;
            var i = new ProcessStartInfo(P("Syringe.exe"), "\"gamemd.exe\" " + (spawn ? "-SPAWN " : "") + (window ? "-win " : "") + "-LOG") { WorkingDirectory = Dir, UseShellExecute = !unix };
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
            say(L.S("Đang tải mod...", "Downloading mod...")); byte[] z = Get(ModZip, kb => say(L.S("Đang tải mod: {0} KB", "Downloading mod: {0} KB", kb))); string sha = Regex.Match(Encoding.ASCII.GetString(z, Math.Max(0, z.Length - 40), Math.Min(40, z.Length)), "^[0-9a-f]{40}$").Value;
            var want = new Dictionary<string, byte[]>(StringComparer.OrdinalIgnoreCase); var art = new Dictionary<string, byte[]>(StringComparer.OrdinalIgnoreCase); byte[] sound = null, ai = null;
            using (var a = new ZipArchive(new MemoryStream(z), ZipArchiveMode.Read))
                foreach (var e in a.Entries)
                {
                    if (e.Name.Length == 0) continue; string p = e.FullName.Substring(e.FullName.IndexOf('/') + 1); string[] d = p.Split('/');
                    if (Has(MixFile) && (d[0] == "assets" && d.Length == 3 && !e.Name.EndsWith(".csf") || d[0] == "mod" && d.Length == 3 && d[1] == "dev" && e.Name.EndsWith(".pcx"))) art[e.Name] = Read(e);       // goi gon: hinh va tieng nam trong MIX
                    else if (d[0] == "assets" && d.Length == 3) want[e.Name] = Read(e);
                    else if (p == "mod/rulesmod.ini" || p == "mod/artmod.ini" || d[0] == "mod" && d.Length == 3 && d[1] == "dev") want[e.Name] = Read(e);
                    else if (p == "mod/soundmod.ini") sound = Read(e);
                    else if (p == "mod/aimod.ini") ai = Read(e);
                    else if (d[0] == "client" && d.Length == 2 && p.EndsWith(".bat")) want[e.Name] = Read(e);
                    else if (d[0] == "client" && d.Length == 2) want[Home + "/" + e.Name] = Read(e);
                    else if (d[0] == "launcher" && HasPlayClient) want[p.Substring(9)] = Read(e);                                                                     // cau hinh va giao dien cua client kieu MO
                }
            if (!want.ContainsKey("rulesmod.ini") || want.Count + art.Count < 50) throw new Exception(L.S("Gói tải về không giống mod (chỉ có {0} file). Chưa thay gì.", "The download does not look like the mod (only {0} files). Nothing was changed.", want.Count + art.Count));
            foreach (var m in new[] { new KeyValuePair<string, byte[]>("soundmd.ini", sound), new KeyValuePair<string, byte[]>("aimd.ini", ai) })
                if (m.Value != null && Has(m.Key)) { Ini s = Ini.Load(P(m.Key)); s.Merge(new Ini(Ini.Raw.GetString(m.Value)), false); want[m.Key] = Ini.Raw.GetBytes(s.ToString()); }
            if (want.ContainsKey("test.ini") && Has("test.ini")) { Ini s = Ini.Load(P("test.ini")); s.Merge(new Ini(Ini.Raw.GetString(want["test.ini"])), true); want["test.ini"] = Ini.Raw.GetBytes(s.ToString()); }     // giu phan rieng cua nguoi dung
            string list = P(Home, "files.txt"), back = P(Home, "backup", DateTime.Now.ToString("yyyyMMdd-HHmmss")); int changed = 0, added = 0, gone = 0;
            if (art.Count > 0) PutMix(art, back, ref changed, ref added, ref gone);
            foreach (var w in want)
            {
                string t = P(w.Key); byte[] old = File.Exists(t) ? File.ReadAllBytes(t) : null; if (old != null && old.SequenceEqual(w.Value)) continue;
                if (old != null) { Keep(back, w.Key, t); changed++; } else added++;
                Directory.CreateDirectory(Path.GetDirectoryName(t)); File.WriteAllBytes(t, w.Value);
            }
            if (File.Exists(list)) foreach (string f in File.ReadAllLines(list)) if (f.Length > 0 && !want.ContainsKey(f) && !f.Contains("..") && File.Exists(P(f))) { Keep(back, f, P(f)); File.Delete(P(f)); gone++; }                  // chi xoa file do client tung cai
            File.WriteAllLines(list, want.Keys.Where(k => k != "soundmd.ini" && k != "aimd.ini" && k != "test.ini").ToArray()); if (sha.Length > 0) File.WriteAllText(P(Home, "version.txt"), sha);
            return changed + added + gone == 0 ? L.S("Mod đã là bản mới nhất.", "The mod is up to date.") : L.S("Đã cập nhật: {0} file đổi, {1} file mới, {2} file bỏ.", "Updated: {0} changed, {1} new, {2} removed.", changed, added, gone) + (want.ContainsKey(Home + "/TestClient.cs") && !SameClient() ? L.S(" Client có bản mới: đóng rồi mở lại TestClient.bat.", " The client has a new version: close it and open TestClient.bat again.") : "");
        }
        const string MixFile = "expandmd50.mix";
        // Thay file ngay trong MIX. _mod_client/mix.txt ghi ten file cua repo, nen ltnk*, ggi.shp (khong co tren repo) duoc giu nguyen.
        void PutMix(Dictionary<string, byte[]> art, string back, ref int changed, ref int added, ref int gone)
        {
            if (Running().Length > 0) throw new Exception(L.S("Hãy đóng game trước khi cập nhật.", "Close the game before updating.")); var mix = Mix.Read(File.ReadAllBytes(P(MixFile))); string list = P(Home, "mix.txt"); int was = changed + added + gone;
            Action<string, byte[]> old = (n, v) => { Directory.CreateDirectory(back); File.WriteAllBytes(Path.Combine(back, n), v); };
            foreach (var w in art) { byte[] v; if (!mix.TryGetValue(w.Key, out v)) added++; else if (v.SequenceEqual(w.Value)) continue; else { old(w.Key, v); changed++; } mix[w.Key] = w.Value; }
            if (File.Exists(list)) foreach (string f in File.ReadAllLines(list)) if (f.Length > 0 && !art.ContainsKey(f) && mix.ContainsKey(f)) { old(f, mix[f]); mix.Remove(f); gone++; }
            if (changed + added + gone > was) { File.WriteAllBytes(P(MixFile + ".tam"), Mix.Build(mix)); File.Delete(P(MixFile)); File.Move(P(MixFile + ".tam"), P(MixFile)); }
            File.WriteAllLines(list, art.Keys.ToArray());
            foreach (string f in art.Keys) if (File.Exists(P(f))) { Keep(back, f, P(f)); File.Delete(P(f)); }                                                                  // file roi cu che mat file trong MIX
        }
        public bool HasPlayClient { get { return File.Exists(P("Resources", "clientdx.exe")); } }
        bool SameClient() { string a = P(Home, "TestClient.cs"), b = P(Home, "built.txt"); return !File.Exists(b) || File.Exists(a) && File.ReadAllBytes(a).SequenceEqual(File.ReadAllBytes(b)); }
        static void Keep(string back, string name, string file) { string t = Path.Combine(back, name); Directory.CreateDirectory(Path.GetDirectoryName(t)); File.Copy(file, t, true); }

        // Lay CnCNet Spawner da ghim tu trang phat hanh chinh thuc, doi chieu ma SHA-256
        public string InstallSpawner(Action<string> say)
        {
            string url = SpawnerPin.Split('|')[0], digest = SpawnerPin.Split('|')[1];
            say(L.S("Đang tải {0}", "Downloading {0}", url.Substring(url.LastIndexOf('/') + 1))); byte[] z = Get(url, null);
            string got = string.Concat(SHA256.Create().ComputeHash(z).Select(x => x.ToString("x2")).ToArray()); if (got != digest) throw new Exception(L.S("File tải về sai mã SHA-256, đã bỏ.", "The download has a wrong SHA-256 and was discarded."));
            using (var a = new ZipArchive(new MemoryStream(z), ZipArchiveMode.Read))
            {
                var dll = a.Entries.FirstOrDefault(e => e.Name.Equals(SpawnerDll, StringComparison.OrdinalIgnoreCase)); if (dll == null) throw new Exception(L.S("Trong gói không có {0}.", "The package has no {0}.", SpawnerDll));
                File.WriteAllBytes(P(SpawnerDll), Read(dll)); var lic = a.Entries.FirstOrDefault(e => e.Name == "LICENSE.md"); Directory.CreateDirectory(P(Home)); if (lic != null) File.WriteAllBytes(P(Home, "CnCNet-Spawner-LICENSE.md"), Read(lic));
            }
            return L.S("Đã cài CnCNet Spawner {0}.", "CnCNet Spawner {0} installed.", Regex.Match(url, "download/([^/]+)/").Groups[1].Value);
        }

        // Gom log, anh chup va cau hinh thanh mot ZIP; an ten tai khoan Windows, khong kem file .dmp
        public string Report(string note)
        {
            string dir = P(Home, "bao_loi"); Directory.CreateDirectory(dir); string file = Path.Combine(dir, "bao-loi-" + DateTime.Now.ToString("yyyyMMdd-HHmmss") + ".zip"); string user = Environment.UserName;
            using (var fs = File.Create(file)) using (var z = new ZipArchive(fs, ZipArchiveMode.Create))
            {
                Action<string, byte[]> put = (n, b) => { using (var o = z.CreateEntry(n).Open()) o.Write(b, 0, b.Length); };
                Action<string, string> text = (n, p) => { try { using (var r = new FileStream(p, FileMode.Open, FileAccess.Read, FileShare.ReadWrite)) { var m = new MemoryStream(); r.CopyTo(m); string t = Ini.Raw.GetString(m.ToArray()); if (user.Length > 2) t = Regex.Replace(t, Regex.Escape(user), "USER", RegexOptions.IgnoreCase); put(n, Ini.Raw.GetBytes(t)); } } catch (IOException) { } };
                var info = new StringBuilder(L.S("Mô tả: ", "Note: ") + note + "\r\nMod: " + (Commit.Length > 0 ? Commit : "?") + "\r\n");
                foreach (string f in new[] { "gamemd.exe", "Syringe.exe", "Ares.dll", "Phobos.dll", SpawnerDll }) info.Append(f + ": " + (Has(f) ? new FileInfo(P(f)).Length + L.S(" byte, bản ", " bytes, version ") + VersionOf(f) : L.S("KHÔNG CÓ", "MISSING")) + "\r\n");
                Ini vd = Ini.Load(P("RA2MD.INI")); info.Append(L.S("Màn hình: ", "Display: ") + vd.Get("Video", "ScreenWidth", "?") + "x" + vd.Get("Video", "ScreenHeight", "?") + ", Video.Windowed=" + vd.Get("Video", "Video.Windowed", "?") + ", ddraw.dll " + (Has("ddraw.dll") ? VersionOf("ddraw.dll") : "-") + "\r\n");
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
        static string[] Sides { get { return new[] { L.S("Mỹ (America)", "America"), L.S("Châu Âu (EU Coalition)", "European Coalition"), L.S("Thái Bình Dương (Pacific)", "Pacific Coalition"), L.S("Nga (Russia)", "Russia"), L.S("Đông Âu (Eastern Bastion)", "Eastern Bastion"), L.S("Mỹ Latinh (Latin Union)", "Latin Union"), "Yuri" }; } }
        static string[] Colors { get { return new[] { L.S("Vàng", "Yellow"), L.S("Đỏ", "Red"), L.S("Xanh dương", "Blue"), L.S("Xanh lá", "Green"), L.S("Cam", "Orange"), L.S("Xanh trời", "Sky blue"), L.S("Tím", "Purple"), L.S("Hồng", "Pink") }; } }
        static readonly int[] Money = { 10000, 30000, 100000, 500000 }, Hp = { 256, 110, 50 };
        readonly Game game; readonly Units units; readonly Dictionary<string, Control> inputs = new Dictionary<string, Control>(); readonly RadioButton[] modes = new RadioButton[3];
        ComboBox side, color, money, speed, enemy, enemySide, rank, health, view, zoom; CheckBox fast, fight; TextBox mapPath, note; Label status, checks; Button play, update, spawner; Panel own, foe, info; Label infoText; readonly List<Control> rangeOnly = new List<Control>(); bool was, waiting, ownEu; int crashes; Button lang; static DateTime started = DateTime.Now; static string keep = ""; public bool Again; readonly System.Windows.Forms.Timer timer = new System.Windows.Forms.Timer { Interval = 1000 };

        public MainForm(Game g)
        {
            game = g; units = new Units(g.P(Game.Home, "units.ini")); Text = "US Mod Test Client"; ClientSize = new Size(1100, 712); FormBorderStyle = FormBorderStyle.FixedSingle; MaximizeBox = false; BackColor = Ui.Bg; ForeColor = Ui.Text; Font = Ui.F; AutoScaleMode = AutoScaleMode.None; StartPosition = FormStartPosition.CenterScreen;
            Header(); Left_(); Range(); Footer(); Load_(); side.SelectedIndexChanged += (s, e) => { if (Eu != ownEu) { Own(); LoadPicks(); Sync(); } }; if (Eu != ownEu) { Own(); LoadPicks(); } Sync(); Checks(); Hint(); crashes = game.Snapshots().Length; timer.Tick += (s, e) => Watch(); timer.Start(); FormClosing += (s, e) => { timer.Stop(); Save_(); };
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
            Ui.Label(p, "US MOD TEST CLIENT", 20, 12, 420, Ui.Big, Ui.Text); Ui.Label(p, L.S("Chọn bên ngoài, bấm một nút là vào thẳng trận", "Set it up here, then one click drops you into the match"), 21, 46, 420, Ui.F, Ui.Dim);
            lang = Ui.Button(p, L.En ? "Tiếng Việt" : "English", 470, 26, 100, 30, Ui.Field, (s, e) => { L.En = !L.En; keep = note.Text; Again = true; Close(); });        // luu lua chon roi dung lai cua so bang tieng kia
        }
        void Left_()
        {
            var a = Ui.Box(this, L.S("Chế độ", "Mode"), 14, 98, 300, 158); string[] n = { L.S("Thao trường: đặt sẵn nhà, quân, bia", "Test range: base, army, targets"), L.S("Skirmish: đánh AI trên map phẳng", "Skirmish: AI on a flat map"), L.S("Map có sẵn (.map, .yrm, .mpr)", "Existing map (.map, .yrm, .mpr)") };
            for (int i = 0; i < 3; i++) { var r = new RadioButton { Text = n[i], Left = 16, Top = 40 + i * 26, Width = 274, Height = 24, Checked = i == 0, Font = Ui.F, ForeColor = Ui.Text }; r.CheckedChanged += (s, e) => Sync(); a.Controls.Add(r); modes[i] = r; }
            mapPath = new TextBox { Left = 16, Top = 122, Width = 190, BackColor = Ui.Field, ForeColor = Ui.Text, BorderStyle = BorderStyle.FixedSingle, ReadOnly = true, Font = Ui.F }; a.Controls.Add(mapPath);
            Ui.Button(a, L.S("Chọn...", "Browse..."), 212, 120, 74, 26, Ui.Field, (s, e) => { using (var d = new OpenFileDialog { Filter = L.S("Bản đồ RA2/YR", "RA2/YR maps") + "|*.map;*.yrm;*.mpr", InitialDirectory = game.Dir }) if (d.ShowDialog() == DialogResult.OK) { mapPath.Text = d.FileName; modes[2].Checked = true; } });
            var b = Ui.Box(this, L.S("Cài đặt trận", "Match settings"), 14, 268, 300, 320); int y = 40; Func<string, string[], int, ComboBox> row = (t, v, d) => { var l = Ui.Label(b, t, 16, y + 3, 100, Ui.F, Ui.Dim); var c = Ui.Combo(b, 118, y, 168, v, Math.Max(0, d)); y += 25; if (d < 0) rangeOnly.AddRange(new Control[] { l, c }); return c; };
            side = row(L.S("Phe mình", "Country"), Sides, 0); color = row(L.S("Màu", "Colour"), Colors, 2); money = row(L.S("Tiền", "Credits"), new[] { "10 000", "30 000", "100 000", "500 000" }, 2); speed = row(L.S("Tốc độ", "Speed"), new[] { L.S("Nhanh nhất", "Fastest"), L.S("Nhanh hơn", "Faster"), L.S("Nhanh", "Fast"), L.S("Vừa", "Medium"), L.S("Chậm", "Slow"), L.S("Chậm hơn", "Slower"), L.S("Chậm nhất", "Slowest") }, 2);
            enemy = row(L.S("Địch", "Enemy"), new[] { L.S("Đứng yên", "Idle"), L.S("AI dễ", "Easy AI"), L.S("AI vừa", "Medium AI"), L.S("AI khó", "Hard AI") }, 0); enemySide = row(L.S("Phe địch", "Enemy country"), Sides, 3); rank = row(L.S("Cấp quân mình", "My veterancy"), new[] { L.S("Lính mới", "Rookie"), "Veteran", "Elite" }, -1); health = row(L.S("Máu", "Health"), new[] { L.S("Đầy", "Full"), L.S("Hư hại (vàng)", "Damaged (yellow)"), L.S("Nguy kịch (đỏ)", "Critical (red)") }, -1);
            view = row(L.S("Màn hình", "Display"), new[] { L.S("Toàn màn hình", "Full screen"), L.S("Cửa sổ phủ kín", "Borderless window"), L.S("Cửa sổ có viền", "Framed window") }, 0); zoom = row(L.S("Cỡ hình", "Picture size"), new[] { L.S("To", "Large"), L.S("Vừa", "Medium"), L.S("Nhỏ, nét nhất", "Small, sharpest"), L.S("Giữ như trong game", "Keep the game setting") }, 1); view.SelectedIndexChanged += (s, e) => zoom.Enabled = view.SelectedIndex != 1;
            fast = Ui.Check(b, L.S("Xây nhanh", "Fast build"), 16, y + 2, 110, true); fight = Ui.Check(b, L.S("Bia bắn trả", "Targets fire back"), 140, y + 2, 140, false); rangeOnly.Add(fight);
        }
        void Group(Panel p, string g, string title, int x, int y, int w, bool tick)
        {
            Ui.Label(p, title, x, y, w - 124, Ui.B, Ui.Amber); var all = new Label { Text = L.S("chọn hết / bỏ", "all / none"), Left = x + w - 122, Top = y + 1, Width = 120, Height = 20, ForeColor = Ui.Dim, Cursor = Cursors.Hand, Font = Ui.F, TextAlign = ContentAlignment.TopRight }; p.Controls.Add(all); y += 26; var mine = new List<Control>();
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
            Own();
            foe = Ui.Box(this, L.S("Bia tập bắn", "Targets"), 838, 98, 248, 490); Group(foe, "TargetInfantry", L.S("BỘ BINH", "INFANTRY"), 16, 42, 218, false); Group(foe, "TargetVehicles", L.S("XE, MÁY BAY", "VEHICLES, AIR"), 16, 180, 218, false); Group(foe, "TargetBuildings", L.S("CÔNG TRÌNH", "BUILDINGS"), 16, 345, 218, true);
            info = Ui.Box(this, "", 326, 98, 760, 490); infoText = Ui.Label(info, "", 30, 60, 700, Ui.F, Ui.Text); infoText.Height = 380; rangeOnly.Add(foe);
        }
        // khung quan minh theo phe dang chon; doi giua My va Chau Au thi dung lai khung nay, lua chon cua tung phe duoc nho rieng
        bool Eu { get { return Setup.SideIds[side.SelectedIndex] == Setup.Europe; } }
        void Own()
        {
            if (own != null) { Save_(); foreach (string k in inputs.Keys.Where(k => !k.StartsWith("Target")).ToList()) inputs.Remove(k); rangeOnly.Remove(own); Controls.Remove(own); own.Dispose(); }
            string e = Eu ? "EU." : ""; ownEu = Eu;
            own = Ui.Box(this, Eu ? L.S("Quân mình: Châu Âu", "My forces: Europe") : L.S("Quân mình: Mỹ", "My forces: America"), 326, 98, 500, 490); Group(own, e + "Buildings", L.S("CÔNG TRÌNH", "BUILDINGS"), 16, 42, 215, true); Group(own, e + "Infantry", L.S("BỘ BINH", "INFANTRY"), 258, 42, 226, false); Group(own, e + "Vehicles", L.S("XE", "VEHICLES"), 258, Math.Max(216, 76 + 27 * units.G[e + "Infantry"].Count), 226, false); rangeOnly.Add(own);
            int y = Math.Max(348, 76 + 23 * units.G[e + "Buildings"].Count); Ui.Label(own, L.S("TRONG TRẬN", "IN THE MATCH"), 16, y, 200, Ui.B, Ui.Amber);
            foreach (string t in new[] { Eu ? L.S("Harrier: xây tại Air Force Command.", "Harrier: build it at Air Force Command.") : L.S("F-22, Thunderbird: Air Force Command.", "F-22, Thunderbird: Air Force Command."), L.S("Thêm quân: nút Base, US Army,", "More units: Base, US Army,"), L.S("EU Army, Targets ở thanh bên.", "EU Army and Targets on the sidebar.") }) Ui.Label(own, t, 16, y += 21, 236, Ui.F, Ui.Dim);
        }
        void Footer()
        {
            play = Ui.Button(this, L.S("VÀO TRẬN", "PLAY"), 14, 600, 300, 58, Ui.Blue, (s, e) => Play()); play.Font = Ui.Big;
            Ui.Button(this, L.S("Đóng game", "Close game"), 326, 600, 116, 58, Ui.Field, (s, e) => { if (Game.Running().Length == 0) Say(L.S("Game không chạy.", "The game is not running."), Ui.Dim); else if (!Game.StopGame()) Say(L.S("Windows không cho đóng game. Hãy đóng bằng tay, hoặc mở client bằng quyền quản trị.", "Windows refused to close the game. Close it by hand, or run the client as administrator."), Ui.Amber); });
            Ui.Button(this, L.S("Mở menu game", "Game menu"), 450, 600, 124, 58, Ui.Field, (s, e) => Try(() => { Video v = Screen_(); game.Options(v); game.Start(false, v.Mode != 0); Say(L.S("Đang mở game theo cách thường.", "Starting the game the normal way."), Ui.Dim); }));
            update = Ui.Button(this, L.S("Cập nhật mod", "Update mod"), 582, 600, 122, 58, Ui.Field, (s, e) => Work(() => game.Update(SayAsync)));
            spawner = Ui.Button(this, L.S("Cài Spawner", "Install Spawner"), 712, 600, 114, 58, Ui.Field, (s, e) => Work(() => { try { return game.InstallSpawner(SayAsync); } catch (Exception x) { throw new Exception(x.Message + L.S(" Có thể tải tay ở {0}", " You can download it by hand from {0}", "github.com/CnCNet/yrpp-spawner/releases")); } }));
            note = new TextBox { Left = 838, Top = 600, Width = 248, Height = 27, BackColor = Ui.Field, ForeColor = Ui.Text, BorderStyle = BorderStyle.FixedSingle, Font = Ui.F, Text = keep }; Controls.Add(note); Ui.Button(this, L.S("Gói báo lỗi (ghi mô tả ở trên)", "Bug report (describe it above)"), 838, 629, 248, 29, Ui.Field, (s, e) => MakeReport());
            status = Ui.Label(this, L.S("Sẵn sàng.", "Ready."), 14, 666, 1072, Ui.B, Ui.Text); checks = Ui.Label(this, "", 14, 688, 1070, Ui.F, Ui.Dim);
        }
        void Say(string t, Color c) { status.ForeColor = c; status.Text = t; }
        void SayAsync(string t) { BeginInvoke((Action)(() => Say(t, Ui.Amber))); }
        void Try(Action a) { try { a(); } catch (Exception e) { Say(L.S("Lỗi: ", "Error: ") + e.Message, Ui.Amber); } }
        void Work(Func<string> f)
        {
            if (Game.Running().Length > 0) { Say(L.S("Hãy đóng game trước rồi làm lại.", "Close the game first, then try again."), Ui.Amber); return; }
            lang.Enabled = update.Enabled = spawner.Enabled = play.Enabled = false; new Thread(() => { string r; Color c = Ui.Green; try { r = f(); } catch (Exception e) { r = L.S("Lỗi: ", "Error: ") + e.Message; c = Ui.Amber; } try { BeginInvoke((Action)(() => { Say(r, c); lang.Enabled = update.Enabled = spawner.Enabled = play.Enabled = true; Checks(); })); } catch (InvalidOperationException) { } }) { IsBackground = true }.Start();
        }
        void Hint() { if (!game.Has(Game.SpawnerDll)) Say(L.S("Lần đầu dùng: bấm Cài Spawner để vào trận không cần menu.", "First run: press Install Spawner to skip the game menu."), Ui.Amber); else if (game.SpawnerCrashes) Say(L.S("Spawner 0.0.0.18 làm văng game khi bấm Esc. Bấm Cài Spawner để đổi sang 0.0.0.17.", "Spawner 0.0.0.18 crashes the game on Esc. Press Install Spawner to switch to 0.0.0.17."), Ui.Amber); }
        void Checks()
        {
            var sb = new StringBuilder(); foreach (string f in new[] { "gamemd.exe", "Syringe.exe", "Ares.dll", "Phobos.dll", Game.SpawnerDll }) sb.Append((game.Has(f) ? "✓ " : L.S("✗ THIẾU ", "✗ MISSING ")) + f + "     ");
            string v = game.Commit; sb.Append(v.Length > 7 ? "Mod: " + v.Substring(0, 7) : L.S("Mod: chưa cập nhật qua client", "Mod: not updated through the client yet")); checks.Text = sb.ToString(); spawner.BackColor = game.Has(Game.SpawnerDll) && !game.SpawnerCrashes ? Ui.Field : Color.FromArgb(150, 96, 20);
        }
        void Sync()
        {
            if (info == null) return; bool r = modes[0].Checked; foreach (Control c in rangeOnly) c.Visible = r; info.Visible = !r;
            infoText.Text = (modes[1].Checked
                ? L.S("SKIRMISH TRÊN MAP PHẲNG\n\nHai bên bắt đầu từ MCV, map 110 x 110, có 6 bãi quặng.\nDùng để thử thứ tự xây, tốc độ kiếm tiền và cân bằng với AI.", "SKIRMISH ON A FLAT MAP\n\nBoth sides start with an MCV on a 110 x 110 map with 6 ore fields.\nUse it to test build order, income and balance against the AI.")
                : L.S("MAP CÓ SẴN\n\nChọn file .map, .yrm hoặc .mpr ở ô bên trái. File gốc không bị sửa, client chỉ dùng bản sao.\nTrận có 1 người chơi và 1 AI.", "EXISTING MAP\n\nPick a .map, .yrm or .mpr file on the left. The original is not changed, the client uses a copy.\nThe match has 1 player and 1 AI."))
                + L.S("\n\nPhe, màu, tiền, tốc độ, mức AI lấy ở cột bên trái.\nĐịch để \"Đứng yên\" thì AI không xây, không tấn công.\nXây nhanh có tác dụng cho cả hai bên.\n\nTrong trận, thanh bên có sẵn các nút Cheat, Base, US Army, EU Army, Target Dummies.", "\n\nCountry, colour, credits, speed and AI level come from the left column.\nWith Enemy set to \"Idle\" the AI does not build or attack.\nFast build applies to both sides.\n\nIn the match, the sidebar has the Cheat, Base, US Army, EU Army and Target Dummies buttons.");
        }
        Video Screen_() { return new Video { Mode = view.SelectedIndex, Zoom = zoom.SelectedIndex }; }
        public Setup Read()
        {
            var s = new Setup { Mode = modes[0].Checked ? Mode.Range : modes[1].Checked ? Mode.Skirmish : Mode.MapFile, MapFile = mapPath.Text, Side = Setup.SideIds[side.SelectedIndex], Color = color.SelectedIndex, Credits = Money[money.SelectedIndex], Speed = speed.SelectedIndex, Enemy = enemy.SelectedIndex, EnemySide = Setup.SideIds[enemySide.SelectedIndex], Rank = rank.SelectedIndex * 100, Health = Hp[health.SelectedIndex], FastBuild = fast.Checked, FightBack = fight.Checked, Seed = new Random().Next(1, int.MaxValue) };
            foreach (var g in units.G.Where(q => q.Value.All(i => inputs.ContainsKey(q.Key + "." + i.Id)))) s.Pick[g.Key] = g.Value.Select(i => { Control c = inputs[g.Key + "." + i.Id]; return new Item { Id = i.Id, Name = i.Name, W = i.W, H = i.H, Count = c is CheckBox ? (((CheckBox)c).Checked ? 1 : 0) : (int)((NumericUpDown)c).Value }; }).ToList();
            return s;
        }
        void Play()
        {
            foreach (string f in new[] { "gamemd.exe", "Syringe.exe", Game.SpawnerDll }) if (!game.Has(f)) { Say(L.S("Thiếu {0}.", "{0} is missing.", f) + (f == Game.SpawnerDll ? L.S(" Bấm Cài Spawner trước.", " Press Install Spawner first.") : ""), Ui.Amber); return; }
            if (game.SpawnerCrashes) { Work(() => game.InstallSpawner(SayAsync) + L.S(" Bản cũ làm văng game khi bấm Esc. Bấm Vào trận lần nữa.", " The old version crashed the game on Esc. Press Play again.")); return; }
            Setup s = Read(); if (s.Mode == Mode.MapFile && !File.Exists(s.MapFile)) { Say(L.S("Chưa chọn file bản đồ.", "No map file selected."), Ui.Amber); return; }
            if (!Game.StopGame()) { Say(L.S("Không đóng được trận cũ. Hãy đóng bằng tay rồi bấm lại.", "Could not close the previous match. Close it by hand and try again."), Ui.Amber); return; }
            Try(() => { Save_(); s.Video = Screen_(); game.Prepare(s); crashes = game.Snapshots().Length; started = DateTime.Now; waiting = true; game.Start(true, s.Video.Mode != 0); Say(L.S("Đang vào trận. Muốn thoát nhanh: Alt+F4, cửa sổ này vẫn giữ nguyên lựa chọn.", "Starting the match. Quick exit: Alt+F4. This window keeps your choices."), Ui.Green); });
        }
        void MakeReport() { Try(() => { string f = game.Report(note.Text); Say(L.S("Đã tạo {0}. Gửi file này kèm một câu mô tả.", "Created {0}. Send this file with a short description.", Path.GetFileName(f)), Ui.Green); if ((int)Environment.OSVersion.Platform != 4) Process.Start("explorer.exe", "/select,\"" + f + "\""); }); }
        void Watch()
        {
            bool on = Game.Running().Length > 0; play.Text = on ? L.S("VÀO TRẬN MỚI", "NEW MATCH") : L.S("VÀO TRẬN", "PLAY");
            if (was && !on) { int n = game.Snapshots().Length; if (n > crashes) Say(L.S("Game vừa văng và có log. Ghi mô tả rồi bấm Gói báo lỗi.", "The game crashed and left a log. Describe it, then press Bug report."), Ui.Amber); else Say(L.S("Đã thoát trận sau {0} giây. Sẵn sàng cho trận tiếp.", "Match ended after {0} seconds. Ready for the next one.", (int)(DateTime.Now - started).TotalSeconds), Ui.Text); crashes = n; }
            if (waiting && on) waiting = false; if (waiting && (DateTime.Now - started).TotalSeconds > 25) { waiting = false; Say(L.S("Game chưa lên sau 25 giây. Bấm Gói báo lỗi để gửi syringe.log.", "The game did not start within 25 seconds. Press Bug report to pack syringe.log."), Ui.Amber); }
            was = on;
        }
        string Cfg { get { return game.P(Game.Home, "settings.ini"); } }
        IEnumerable<KeyValuePair<string, ComboBox>> Combos() { return new[] { "bloc", "color", "money", "speed", "enemy", "enemyBloc", "rank", "health", "view", "zoom" }.Zip(new[] { side, color, money, speed, enemy, enemySide, rank, health, view, zoom }, (a, b) => new KeyValuePair<string, ComboBox>(a, b)); }
        void Save_()
        {
            try
            {
                Ini i = Ini.Load(Cfg); foreach (var c in Combos()) i.Set("Match", c.Key, c.Value.SelectedIndex.ToString()); i.Set("Match", "fast", fast.Checked ? "1" : "0"); i.Set("Match", "fight", fight.Checked ? "1" : "0"); i.Set("Match", "lang", L.En ? "en" : "vi"); i.Set("Match", "mode", modes[0].Checked ? "0" : modes[1].Checked ? "1" : "2");
                foreach (var c in inputs) i.Set("Pick", c.Key, c.Value is CheckBox ? (((CheckBox)c.Value).Checked ? "1" : "0") : ((NumericUpDown)c.Value).Value.ToString()); File.WriteAllText(Cfg, i.ToString()); File.WriteAllText(game.P(Game.Home, "last_map.txt"), mapPath.Text, Encoding.UTF8);
            }
            catch (IOException) { } catch (UnauthorizedAccessException) { }
        }
        void Load_()
        {
            Ini i = Ini.Load(Cfg); int n; Func<string, string, int> g = (s, k) => int.TryParse(i.Get(s, k, ""), out n) ? n : -1;
            foreach (var c in Combos()) { int v = g("Match", c.Key); if (v >= 0 && v < c.Value.Items.Count) c.Value.SelectedIndex = v; } if (g("Match", "fast") >= 0) { fast.Checked = g("Match", "fast") == 1; fight.Checked = g("Match", "fight") == 1; }
            int m = g("Match", "mode"); if (m >= 0 && m < 3) modes[m].Checked = true; string lm = game.P(Game.Home, "last_map.txt"); if (File.Exists(lm)) mapPath.Text = File.ReadAllText(lm).Trim();
            LoadPicks();
        }
        void LoadPicks()
        {
            Ini i = Ini.Load(Cfg); int n; Func<string, string, int> g = (s, k) => int.TryParse(i.Get(s, k, ""), out n) ? n : -1;
            foreach (var c in inputs) { int v = g("Pick", c.Key); if (v < 0) continue; if (c.Value is CheckBox) ((CheckBox)c.Value).Checked = v == 1; else ((NumericUpDown)c.Value).Value = Math.Min(10, v); }
        }
    }

    static class Program
    {
        [STAThread]
        static int Main(string[] a)
        {
            string dir = Path.GetDirectoryName(Path.GetDirectoryName(Path.GetFullPath(System.Reflection.Assembly.GetExecutingAssembly().Location))); var g = new Game(dir); L.En = Ini.Load(g.P(Game.Home, "settings.ini")).Get("Match", "lang", "vi") == "en";
            string ask = a.Length > 0 && !a[0].StartsWith("--") ? a[0] : "";
            if (a.Length > 0 && ask == "")                                                                                                         // dung cho kiem thu tu dong
            {
                try
                {
                    if (a[0] == "--update") Console.WriteLine(g.Update(x => { })); else if (a[0] == "--spawner") Console.WriteLine(g.InstallSpawner(x => { })); else if (a[0] == "--check") Console.WriteLine(g.SpawnerCrashes ? "BAD" : "OK"); else if (a[0] == "--screen") g.Options(new Video { Mode = int.Parse(a[1]), Zoom = int.Parse(a[2]) }); else if (a[0] == "--report") Console.WriteLine(g.Report(a.Length > 1 ? a[1] : ""));
                    else if (a[0] == "--prepare") { var s = new Setup { Seed = 1, Pick = new Units(g.P(Game.Home, "units.ini")).G }; if (a.Length > 1) s.Mode = (Mode)Enum.Parse(typeof(Mode), a[1]); if (a.Length > 2) s.MapFile = a[2]; if (a.Length > 4) s.Side = int.Parse(a[4]); if (a.Length > 3 && a[3] != "") foreach (var p in s.Pick.Values) foreach (Item i in p) i.Count = i.H > 1 || i.W > 1 || p == s.Pick["TargetBuildings"] ? 1 : int.Parse(a[3]); g.Prepare(s); }
                    return 0;
                }
                catch (Exception e) { Console.Error.WriteLine(e); return 1; }
            }
            Application.EnableVisualStyles(); Application.SetCompatibleTextRenderingDefault(false);
            try
            {
                if (ask == "update" || ask == "report")                                                                              // goi tu nut Update Mod, Bug Report cua client kieu MO
                {
                    if (ask == "update") { MessageBox.Show(g.Update(x => { }) + (g.HasPlayClient ? L.S("\nĐóng rồi mở lại client để thấy giao diện mới.", "\nClose and reopen the client to see interface changes.") : ""), L.S("Cập nhật mod", "Update mod")); return 0; }
                    string z = g.Report("client"); try { Process.Start("explorer.exe", "/select,\"" + z + "\""); } catch (Exception) { } MessageBox.Show(L.S("Đã tạo gói báo lỗi:\n{0}", "Report created:\n{0}", z), L.S("Báo lỗi", "Bug report")); return 0;
                }
                Point? at = null; while (true) { var f = new MainForm(g); if (at != null) { f.StartPosition = FormStartPosition.Manual; f.Location = at.Value; } Application.Run(f); if (!f.Again) return 0; at = f.Location; }
            } catch (Exception e) { MessageBox.Show(e.ToString(), "US Mod Test Client"); return 1; }
        }
    }
}
