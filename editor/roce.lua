-- Thu vien lenh cua mod cho Lua Script Terminal / may chu MCP cua FA2sp. Moi lan chay noi tep nay truoc script cua ban.
-- Toa do la o (x, y) cua trinh ve. Ten bo tile dung nguyen nhu trong danh sach Tile/Ground.
roce = {}
local _sets
function roce.set(name)                                  -- {index, start, count}
    if not _sets then _sets = {} for _, t in ipairs(get_tilesets()) do _sets[t.name] = t.index end end
    local i = _sets[name] or error("khong co bo tile: " .. name)
    local t = get_tileset_info(i)
    return { index = i, start = t.start, count = t.count }
end

-- tam doi xung qua tam ban do (cho ban do 2 nguoi): (x,y) <-> (c-x, c-y)
local _c
function roce.center_sum()
    if _c then return _c end
    local best, bad = nil, math.huge
    local n = iso_size()
    for c = n - 2, n + 2 do
        local b = 0
        for x = 0, n - 1 do for y = 0, n - 1 do
            if in_map(x, y) and not in_map(c - x, c - y) then b = b + 1 end
        end end
        if b < bad then best, bad = c, b end
    end
    _c = best
    return _c
end
function roce.mirror(x, y) local c = roce.center_sum() return c - x, c - y end

local function put(x, y, tile)
    if not in_map(x, y) then return false end
    local c = get_cell(x, y)
    c.tile = tile c.subtile = 0
    c:apply()
    return true
end

local function plain(x, y)                               -- o dat trong, chua bi thay
    local t = get_cell(x, y).tile
    return t == 0 or t == 65535 or t == -1
end

-- to nhung o ma inside(x,y) tra ve true, trong khung x1..x2, y1..y2; bo nen LAT se tu noi vien
local function paint(name, x1, y1, x2, y2, inside, percent, only_plain)
    local s, n = roce.set(name), 0
    for x = x1, x2 do for y = y1, y2 do
        if in_map(x, y) and inside(x, y) and (not percent or math.random(100) <= percent) and (not only_plain or plain(x, y)) then
            if put(x, y, s.start + math.random(0, s.count - 1)) then n = n + 1 end
        end
    end end
    smooth_lat(x1 - 2, y1 - 2, x2 + 2, y2 + 2)
    return n
end

function roce.rect(name, x1, y1, x2, y2) return paint(name, x1, y1, x2, y2, function() return true end) end

-- dom tron meo mo, trong tu nhien hon hinh vuong. rough 0..1
function roce.blob(name, cx, cy, r, rough)
    rough = rough or 0.35
    local a, b = math.random() * 6.28, math.random() * 6.28
    local R = math.ceil(r * (1 + rough)) + 1
    return paint(name, cx - R, cy - R, cx + R, cy + R, function(x, y)
        local dx, dy = x - cx, y - cy
        local g = math.atan(dy, dx)
        return math.sqrt(dx * dx + dy * dy) <= r * (1 + rough * (0.6 * math.sin(3 * g + a) + 0.4 * math.sin(5 * g + b)))
    end)
end

-- rai chi tiet (hoa, co cao, da vun...) len dat trong
function roce.scatter(name, x1, y1, x2, y2, percent)
    return paint(name, x1, y1, x2, y2, function() return true end, percent or 8, true)
end

local KIND = { building = "BuildingTypes", unit = "VehicleTypes", infantry = "InfantryTypes", aircraft = "AircraftTypes" }
local _ids = {}
function roce.check(kind, id)                            -- bao loi neu id go sai, truoc khi ghi vao ban do
    if not _ids[kind] then
        _ids[kind] = {}
        for _, v in ipairs(get_values(KIND[kind], "rules+map")) do _ids[kind][v] = true end
    end
    if not _ids[kind][id] then error("khong co " .. kind .. " '" .. id .. "'") end
end
-- khong cho dat chong: xe/nha chong nhau trong ban do lam game thieu MCV luc vao tran
local function free(x, y)
    local c = get_cell(x, y)
    if c.building >= 0 or c.unit >= 0 then error("o " .. x .. "," .. y .. " da co nha hoac xe") end
end
function roce.building(house, id, x, y) roce.check("building", id) free(x, y) place_building(house, id, x, y, true) end
function roce.unit(house, id, x, y) roce.check("unit", id) free(x, y) place_unit(house, id, x, y) end
function roce.infantry(house, id, x, y) roce.check("infantry", id) place_infantry(house, id, x, y) end

function roce.start(n, x, y) return place_waypoint(x, y, n) end   -- diem xuat phat nguoi choi n (0..7)
-- ban do moi co san diem 0..7 o giua: xoa het truoc khi dat diem cua ban
function roce.clear_starts() for i = 0, 7 do remove_waypoint(i) end end

-- in du lieu de ve anh toan ban do (python3 tools/editor_mcp.py overview anh.png)
function roce.dump()
    local first = {}
    for _, t in ipairs(get_tilesets()) do first[#first + 1] = { get_tileset_info(t.index).start, t.index, t.name } end
    table.sort(first, function(a, b) return a[1] < b[1] end)
    local function set_of(tile)
        local i = 0
        for _, f in ipairs(first) do if f[1] <= tile then i = f else break end end
        return i
    end
    local n, cells = iso_size(), {}
    for x = 0, n - 1 do for y = 0, n - 1 do
        if in_map(x, y) then
            local c = get_cell(x, y)
            local s = set_of((c.tile == 65535 or c.tile < 0) and 0 or c.tile)
            local mark = ""
            if c.building >= 0 then mark = "B" elseif c.unit >= 0 then mark = "U" elseif c.infantry_1 >= 0 or c.infantry_2 >= 0 or c.infantry_3 >= 0 then mark = "I"
            elseif c.terrain >= 0 then mark = "T" end
            if c.waypoint >= 0 then mark = mark .. "W" end
            cells[#cells + 1] = x .. "," .. y .. "," .. (s == 0 and "" or s[3]) .. "," .. mark
        end
    end end
    print("@@" .. table.concat(cells, ";") .. "@@")
end
