from PIL import Image
base=r'C:/Users/lchh3/stu/Execution_Reference/source/人教版数学教科书八年级下册（2024）_Markdown/assets/pages/'
def crop(n,box,out,scale=2):
    im=Image.open(base+f'page-{n:03d}.png')
    c=im.crop(box)
    c=c.resize((int(c.width*scale),int(c.height*scale)))
    c.save(r'C:/Users/lchh3/stu/Execution_Reference/tmp/'+out)
crop(132,(160,800,1180,1370),'ch23_p132_figs.png',1.6)
crop(133,(480,700,1020,1130),'ch23_p133_g4.png',2.0)
crop(132,(180,150,980,500),'ch23_p132_text.png',1.6)