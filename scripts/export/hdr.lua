function Table(tbl)
  for _,row in ipairs(tbl.head.rows) do
    for _,cell in ipairs(row.cells) do
      for _,b in ipairs(cell.contents) do
        if b.t=='Plain' or b.t=='Para' then
          b.content = { pandoc.RawInline('latex','\\textcolor{white}{'), pandoc.Strong(b.content), pandoc.RawInline('latex','}') }
        end
      end
    end
  end
  return tbl
end
