from PIL import Image
im=Image.open(r'source/人教版数学教科书八年级下册（2024）_Markdown/assets/pages/page-028.png')
im.crop((150,110,1230,420)).resize((1620,465)).save(r'tmp/ch19_p028_a.png')
im.crop((150,410,1230,770)).resize((1620,540)).save(r'tmp/ch19_p028_b.png')
im.crop((150,720,1230,960)).resize((1620,360)).save(r'tmp/ch19_p028_c.png')
im.crop((300,870,1050,1060)).resize((1500,380)).save(r'tmp/ch19_p028_d.png')