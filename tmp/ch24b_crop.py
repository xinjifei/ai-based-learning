from PIL import Image
base=r'C:/Users/lchh3/stu/Execution_Reference/source/人教版数学教科书八年级下册（2024）_Markdown/assets/pages/'
def crop(n,box,out,scale=2):
    im=Image.open(base+f'page-{n:03d}.png')
    c=im.crop(box)
    c=c.resize((int(c.width*scale),int(c.height*scale)))
    c.save(r'C:/Users/lchh3/stu/Execution_Reference/tmp/'+out)
crop(175,(130,720,1170,870),'ch24b_p175_t1.png',1.5)
crop(177,(220,860,960,1110),'ch24b_p177_t2.png',1.7)
crop(179,(220,450,960,670),'ch24b_p179_t3.png',1.7)
crop(179,(220,860,960,1070),'ch24b_p179_t4.png',1.7)
crop(180,(150,400,1180,700),'ch24b_p180_t5.png',1.5)
crop(182,(150,120,1080,700),'ch24b_p182_tables.png',1.5)