from PIL import Image
base=r'C:/Users/lchh3/stu/Execution_Reference/source/人教版数学教科书八年级下册（2024）_Markdown/assets/pages/'
def crop(n,box,out,scale=2):
    im=Image.open(base+f'page-{n:03d}.png')
    c=im.crop(box)
    c=c.resize((int(c.width*scale),int(c.height*scale)))
    c.save(r'C:/Users/lchh3/stu/Execution_Reference/tmp/'+out)
crop(175,(130,760,1200,860),'ch24b_p175_t1_full.png',1.5)
crop(177,(450,960,920,1090),'ch24b_p177_t2_full.png',2.0)
crop(179,(220,470,920,640),'ch24b_p179_t34_full.png',1.8)
crop(182,(130,120,1110,140),'ch24b_p182_top.png',1.5)
crop(182,(130,130,1110,300),'ch24b_p182_top2.png',1.4)