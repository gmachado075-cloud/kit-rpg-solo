import sys,pypdfium2 as p
d=p.PdfDocument(sys.argv[1]);d.init_forms();d[0].render(scale=2,may_draw_forms=True).to_pil().convert('RGB').save(sys.argv[2])
