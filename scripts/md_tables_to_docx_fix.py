import sys, zipfile, re, shutil
src, dst = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(src)
files = {n: z.read(n) for n in z.namelist()}
x = files['word/document.xml'].decode()
widths = [[1150, 1650, 1550, 2400, 2610], [5200, 4160]]
B = '<w:tblBorders>' + ''.join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="A6A6A6"/>' for s in ['top','left','bottom','right','insideH','insideV']) + '</w:tblBorders>'
M = '<w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="100" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar>'
tables = re.split(r'(<w:tbl>.*?</w:tbl>)', x, flags=re.S)
ti = 0
for i, part in enumerate(tables):
    if not part.startswith('<w:tbl>'): continue
    w = widths[ti]; ti += 1
    part = re.sub(r'<w:tblPr>.*?</w:tblPr>', '<w:tblPr><w:tblStyle w:val="Table"/>' + f'<w:tblW w:type="dxa" w:w="{sum(w)}"/><w:jc w:val="left"/>' + B + '<w:tblLayout w:type="fixed"/>' + M + '<w:tblLook w:val="0020" w:firstRow="1" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="0"/></w:tblPr>', part, count=1, flags=re.S)
    part = re.sub(r'<w:tblGrid>.*?</w:tblGrid>', '<w:tblGrid>' + ''.join(f'<w:gridCol w:w="{c}"/>' for c in w) + '</w:tblGrid>', part, count=1, flags=re.S)
    rows = re.split(r'(<w:tr>.*?</w:tr>)', part, flags=re.S)
    r = 0
    for j, row in enumerate(rows):
        if not row.startswith('<w:tr>'): continue
        cells = re.split(r'(<w:tc>.*?</w:tc>)', row, flags=re.S)
        c = 0
        for k, cell in enumerate(cells):
            if not cell.startswith('<w:tc>'): continue
            shade = '<w:shd w:val="clear" w:color="auto" w:fill="D9E2F3"/>' if r == 0 else ''
            cell = cell.replace('<w:tcPr />', f'<w:tcPr><w:tcW w:w="{w[c]}" w:type="dxa"/>{shade}</w:tcPr>', 1)
            if r == 0:
                cell = re.sub(r'<w:r>(<w:rPr>(<w:rStyle [^>]*/>)?)?', lambda m: '<w:r><w:rPr><w:b/></w:rPr>' if not m.group(1) else '<w:r><w:rPr>' + (m.group(2) or '') + '<w:b/>', cell)
            cells[k] = cell; c += 1
        rows[j] = ''.join(cells); r += 1
    tables[i] = ''.join(rows)
x = ''.join(tables)
sect = '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/></w:sectPr>'
x = re.sub(r'<w:sectPr\s*/>|<w:sectPr.*?</w:sectPr>', '', x, flags=re.S).replace('</w:body>', sect + '</w:body>')
x = re.sub(r'<w:pPr>(<w:numPr>.*?</w:numPr>)(<w:pStyle [^>]*/>)', r'<w:pPr>\2\1', x)
files['word/document.xml'] = x.encode()
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as o:
    for n, d in files.items(): o.writestr(n, d)
