-- Retain all citation keys. Only these reviewed arXiv / publication pairs
-- share a row. Similar titles and conference abstracts are not sufficient.
local versions = {
  ["2016IAUS..308..322H"] = "2014arXiv1412.8738H",
  ["2015mgm..conf.2130H"] = "2013arXiv1302.5139H",
  ["2011LNCS.6970...60V"] = "2013arXiv1306.3640V"
}

local kinds = {
  ["paper-conference"] = "Proceedings", chapter = "Book chapter",
  dataset = "Data", software = "Software"
}

-- When both URL and eprint are present Pandoc exposes only the publisher URL.
local preprints = {
  ["2020past.conf..315H"] = "1912.13026",
  ["2023arXiv231208043J"] = "2312.08043"
}

local function category(ref)
  if ref.id == "2013arXiv1302.4380H" then return "Memoir" end
  if ref.id:match("^2016arXiv16110003[67]D$") then return "Report" end
  if ref.id:match("^%d%d%d%deas%.") or ref.id:match("^2025afas%.")
    or ref.id:match("^2018AAS%.") then return "Meeting abstract" end
  if kinds[ref.type] then return kinds[ref.type] end
  if (ref.doi or ""):lower():match("^10%.48550/arxiv%.") then return "Preprint" end
  return "Article"
end

local function decorate(row, ref)
  local year = tostring(ref.issued["date-parts"][1][1])
  local kind = category(ref)
  row.attributes["data-kind"] = kind
  row.attributes["data-doi"] = ref.doi
  -- Nature abbreviates long bylines. Keep all author names searchable.
  local authors = {}
  for _, name in ipairs(ref.author) do
    table.insert(authors, (name.given or "") .. " " .. (name.family or name.literal or ""))
  end
  row.attributes["data-authors"] = table.concat(authors, " ")

  -- Nature uses a separate number and citation. Display year and type
  -- in place of the number so filtering never suggests a publication rank.
  local citation = row.content[1].content[2]
  assert(citation and citation.classes:includes("csl-right-inline"), ref.id)
  -- Nature prints an arXiv identifier three times for unjournalled work.
  -- Keep its formatted byline and link the protected title just as for articles.
  if (ref.doi or ""):lower():match("^10%.48550/arxiv%.") then
    local text = pandoc.Inlines({})
    for _, item in ipairs(citation.content) do
      if item.t == "Span"
          and pandoc.utils.stringify(item) == pandoc.utils.stringify(ref.title) then
        text:insert(pandoc.Link(item.content, "https://doi.org/" .. ref.doi))
        citation.content = text
        break
      end
      text:insert(item)
    end
  end
  -- JCAP article numbers restart each month. Nature omits the issue.
  if pandoc.utils.stringify(ref["container-title"] or "") == "JCAP" then
    local issue = tonumber(pandoc.utils.stringify(ref.issue))
    for _, item in ipairs(citation.content) do
      if item.t == "Strong" and pandoc.utils.stringify(item) == year then
        item.content:insert(pandoc.Str(string.format("(%02d)", issue)))
        break
      end
    end
  end
  local label = pandoc.Div({pandoc.Plain({
    pandoc.Strong(year), pandoc.LineBreak(), pandoc.Str(kind)
  })}, pandoc.Attr("", {"paper-kind"}))
  local links = pandoc.Inlines({})
  local function add(name, url)
    if #links > 0 then links:extend({pandoc.Space(), pandoc.Str("·"), pandoc.Space()}) end
    links:insert(pandoc.Link(name, url))
  end
  local id = preprints[ref.id] or (ref.url or ""):match("^https://arxiv.org/abs/(.+)$")
  if id then
    add("arXiv:" .. id, "https://arxiv.org/abs/" .. id)
  elseif not ref.doi and not ref.url then
    add("NASA ADS", "https://ui.adsabs.harvard.edu/abs/" .. ref.id)
  end
  add("Permalink", "#" .. row.identifier)
  local body = pandoc.Div({pandoc.Plain(citation.content),
    pandoc.Div({pandoc.Plain(links)}, pandoc.Attr("", {"paper-links"}))
  }, pandoc.Attr("", {"paper-body"}))
  row.content = pandoc.Blocks({label, body})
  if versions[ref.id] then
    row.content:insert(1, pandoc.Div({}, pandoc.Attr("ref-" .. versions[ref.id], {"paper-alias"})))
  end
  return row
end

function Pandoc(doc)
  local records, hidden = {}, {}
  for _, ref in ipairs(pandoc.utils.references(doc)) do records[ref.id] = ref end
  for key, alias in pairs(versions) do
    assert(records[key].url and records[key].url == records[alias].url,
      "Check the shared arXiv identifier for " .. key .. " and " .. alias)
    hidden[alias] = true
  end
  doc = pandoc.utils.citeproc(doc)
  return doc:walk({Div = function(div)
    if div.identifier ~= "refs" then return end
    local entries, seen = pandoc.Blocks({}), {}
    for _, row in ipairs(div.content) do
      local key = row.identifier:sub(5)
      if not hidden[key] then
        local ref = records[key]
        for _, identifier in ipairs({ref.doi or "", ref.url or ""}) do
          if identifier ~= "" then
            local value = identifier:lower()
            assert(not seen[value], "Check duplicate identifier " .. value .. " in " .. key)
            seen[value] = true
          end
        end
        entries:insert(decorate(row, ref))
      end
    end
    div.content = entries
    return div
  end})
end
