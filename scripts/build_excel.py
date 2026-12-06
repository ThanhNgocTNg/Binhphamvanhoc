import re, sys, os
P=os.path.abspath(sys.argv[1]); sys.path.insert(0,P)
NAME=sys.argv[2] if len(sys.argv)>2 else "Tac pham"
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.comments import Comment
from script import SEG, TITLE
F="Arial"; hdr=Font(name=F,bold=True,color="FFFFFF"); body=Font(name=F,size=10)
fill=PatternFill("solid",fgColor="2F4B5C"); thin=Side(style="thin",color="BFBFBF"); bd=Border(left=thin,right=thin,top=thin,bottom=thin)
wrap=Alignment(wrap_text=True,vertical="top")
def header(ws,row,H):
    for i,h in enumerate(H,1):
        c=ws.cell(row,i,h); c.font=hdr; c.fill=fill; c.alignment=Alignment(horizontal="center",vertical="center",wrap_text=True); c.border=bd
wb=Workbook()
# Sheet 1: analysis
a=wb.active; a.title="Phân tích kênh"
a["A1"]="Phân tích kịch bản kênh Văn Chương Lập Thể (@vanchuonglapthe)"; a["A1"].font=Font(name=F,bold=True,size=14)
a["A2"]="Dựa trên bản ghi lời thoại tập Ông Già Và Biển Cả (24 phút) và tiêu đề 8 tập gần nhất. Chỉ phân tích cấu trúc, không sao chép lời văn."; a["A2"].font=Font(name=F,italic=True,size=9,color="666666")
header(a,4,["Yếu tố","Kênh làm như thế nào","Ví dụ đã áp dụng (Lão Hạc)"])
rows=[
("Tiêu đề","Tên tác phẩm + một câu hỏi gây tranh luận có cụm từ trong ngoặc kép + \"| Tóm tắt tác phẩm của [tác giả]\".",TITLE),
("Độ dài & nhịp đọc","20–35 phút; tập mẫu khoảng 6.000 âm tiết trong 24 phút (~260 âm tiết/phút), giọng đọc nhanh, đều.","~3.550 âm tiết: khoảng 14 phút ở tốc độ của kênh, 16–18 phút với giọng đọc AI chậm hơn."),
("Hook (1–1,5 phút)","Mở bằng một nghịch lý gắn đời tác giả với câu chuyện, kết thúc bằng đúng câu hỏi trong tiêu đề, rồi mời người xem cùng đi tìm câu trả lời.","Nghịch lý: có 30 đồng bạc và 3 sào vườn mà ăn củ chuối rồi xin bả chó; ông giáo kể chuyện cũng là hình bóng của chính Nam Cao."),
("Giới thiệu tác giả","Ngắn, chỉ chọn những chi tiết tiểu sử soi sáng tác phẩm (phong cách viết, nguồn gốc câu chuyện), kèm lời khuyên tìm đọc sách thật.","Đời thầy giáo nghèo, Sài Gòn, trường tư đóng cửa, làng Đại Hoàng thành làng Vũ Đại; quan niệm nghệ thuật trong Trăng sáng."),
("Phần kể lại","Kể theo trình tự thời gian, rất chi tiết và giàu hình ảnh: con số cụ thể, đồ vật, lời thoại nhân vật, những chi tiết nhỏ mà sách giáo khoa hay bỏ qua.","Thêm: chuyện thách cưới 100 đồng, cô gái lấy con phó lý, ba đồng con biếu, cách lão nói chuyện với cậu Vàng, va li sách của ông giáo, lời bà giáo."),
("Bình phẩm xen kẽ","3–5 đoạn ngắn, mở bằng \"Mình nghĩ…\", \"Đoạn này mình thích nhất…\", đặt ngay sau các cao trào cảm xúc, nối tác phẩm với đời sống người xem.","8 đoạn bình: lần từ chối đầu tiên, nơi tình cha trú ngụ, đánh lừa một con chó, va li sách, nếu ta không cố tìm hiểu họ, cái bẫy người kể chuyện, chết vì nghèo hay vì không muốn phiền ai, ai có lỗi."),
("Lật lại cách đọc quen thuộc","Lấy một câu nổi tiếng hoặc một cách hiểu phổ biến, đặt lại vào ngữ cảnh để cho thấy nó phức tạp hơn.","Cách hiểu \"lão chết vì quá nghèo\" được lật lại: lão có lối thoát nhưng tự đóng từng lối vì lòng tự trọng."),
("Kết","Quay lại câu hỏi mở đầu, trả lời theo hướng hai mặt; mời đọc sách; hỏi người xem một câu để bình luận; kêu gọi đăng ký; câu cuối gợi lại một hình ảnh trong truyện.","Đáng buồn theo một nghĩa khác; hỏi \"nếu là ông giáo, bạn có nhận ra không?\"; câu cuối: cố mà tìm hiểu người quanh mình."),
("Giọng văn","Ngôi \"mình\", thân mật, câu ngắn, hình ảnh cụ thể, gần như không dùng thuật ngữ nhà trường.","Bỏ các cụm như \"giá trị hiện thực, giá trị nhân đạo\" của bản v1, thay bằng lập luận và hình ảnh."),
]
for i,r in enumerate(rows,5):
    for j,v in enumerate(r,1):
        c=a.cell(i,j,v); c.font=body; c.alignment=wrap; c.border=bd
a.column_dimensions["A"].width=22; a.column_dimensions["B"].width=60; a.column_dimensions["C"].width=60
# Sheet 2: script
ws=wb.create_sheet("Kịch bản v2")
ws["A1"]=NAME.upper()+" – Kịch bản (tóm tắt & bình phẩm)"; ws["A1"].font=Font(name=F,bold=True,size=14)
ws["A2"]="Tiêu đề đề xuất:"; ws["A2"].font=Font(name=F,bold=True,size=10); ws["C2"]=TITLE; ws["C2"].font=Font(name=F,size=10)
ws["A3"]="Tốc độ đọc (âm tiết/phút):"; ws["A3"].font=Font(name=F,bold=True,size=10)
ws["C3"]=220; ws["C3"].font=Font(name=F,size=10,color="0000FF"); ws["C3"].fill=PatternFill("solid",fgColor="FFFF00")
ws["C3"].comment=Comment("Ô nhập: sửa theo tốc độ giọng đọc thực tế. Kênh mẫu đọc ~260 âm tiết/phút; giọng AI tiếng Việt thường 200–230.","Claude")
ws["D3"]="← sửa ô vàng này, thời lượng các đoạn tự tính lại"; ws["D3"].font=Font(name=F,italic=True,size=9,color="666666")
H=["STT","Phần","Tiêu đề đoạn","Lời dẫn (voice)","Số âm tiết","Thời lượng ước tính","Bắt đầu","Hình ảnh gợi ý","Hiệu ứng âm thanh"]
header(ws,5,H); r0=6
for k,s in enumerate(SEG):
    r=r0+k
    vals=[s[0],s[1],s[2],s[3],f'=LEN(TRIM(SUBSTITUTE(D{r},CHAR(10)," ")))-LEN(SUBSTITUTE(TRIM(SUBSTITUTE(D{r},CHAR(10)," "))," ",""))+1',
          f"=E{r}/$C$3*60/86400", "=0" if k==0 else f"=G{r-1}+F{r-1}", s[4], s[5]]
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.font=body; c.alignment=wrap; c.border=bd
    ws[f"F{r}"].number_format="[mm]:ss"; ws[f"G{r}"].number_format="[mm]:ss"
    if s[1].startswith("Bình") or s[1]=="Kết":
        for i in range(1,10): ws.cell(r,i).fill=PatternFill("solid",fgColor="FBF1DA")
rl=r0+len(SEG)-1; rt=rl+1
ws.cell(rt,2,"Tổng").font=Font(name=F,bold=True)
ws.cell(rt,5,f"=SUM(E{r0}:E{rl})").font=Font(name=F,bold=True)
c=ws.cell(rt,6,f"=SUM(F{r0}:F{rl})"); c.font=Font(name=F,bold=True); c.number_format="[mm]:ss"
ws.cell(rt+1,2,"Hàng tô vàng nhạt = bình phẩm / kết; hàng trắng = mở đầu, giới thiệu, tóm tắt. Lời dẫn tự viết; các câu trích Nam Cao rất ngắn (tác phẩm đã hết thời hạn bảo hộ).").font=Font(name=F,italic=True,size=9,color="666666")
for col,w in zip("ABCDEFGHI",[5,16,26,90,9,11,9,36,20]): ws.column_dimensions[col].width=w
ws.freeze_panes="D6"
# Sheet 3: voice lines
v=wb.create_sheet("Phụ đề - Voice")
header(v,1,["STT câu","Đoạn","Câu thoại / phụ đề","Số âm tiết","Tên file giọng gợi ý"])
n=0
for s in SEG:
    for para in s[3].split("\n\n"):
        for sent in [x.strip() for x in re.split(r'(?<=[.?!])\s+',para) if x.strip()]:
            n+=1; r=n+1
            vals=[n,s[0],sent,f'=LEN(TRIM(C{r}))-LEN(SUBSTITUTE(TRIM(C{r})," ",""))+1',f"voice_{s[0]:02d}_{n:03d}.mp3"]
            for i,val in enumerate(vals,1):
                c=v.cell(r,i,val); c.font=body; c.alignment=wrap; c.border=bd
for col,w in zip("ABCDE",[8,7,95,10,22]): v.column_dimensions[col].width=w
v.freeze_panes="C2"
wb.save(os.path.join(P,"_tmp.xlsx")); print(n)

# ---- Sheet 4: shot list ----
from shots import SHOTS
from openpyxl import load_workbook
wb=load_workbook(os.path.join(P,"_tmp.xlsx"))
sents=[]
for s in SEG:
    for para in s[3].split("\n\n"):
        for x in [x.strip() for x in re.split(r'(?<=[.?!])\s+',para) if x.strip()]: sents.append((s[0],x))
p=wb.create_sheet("Phân cảnh",2)
p["A1"]=f"PHÂN CẢNH – {len(SHOTS)} cảnh"; p["A1"].font=Font(name=F,bold=True,size=14)
p["A2"]="Thời lượng lấy theo tốc độ đọc ở ô C3 sheet Kịch bản v2. Cột \"Ảnh có sẵn\" = cảnh dùng lại ảnh trong thư mục anh; còn lại cần vẽ mới."; p["A2"].font=Font(name=F,italic=True,size=9,color="666666")
p["A3"]="Số cảnh:"; p["B3"]=f"=COUNTA(A6:A{5+len(SHOTS)})"
p["C3"]="Trung bình mỗi cảnh:"; p["D3"]=f"=AVERAGE(G6:G{5+len(SHOTS)})"; p["D3"].number_format="[mm]:ss"

for c in ("A3","C3","E3"): p[c].font=Font(name=F,bold=True,size=10)
for c in ("B3","D3","F3"): p[c].font=Font(name=F,size=10)
H=["Cảnh","Đoạn","Câu","Lời dẫn trong cảnh","Cỡ cảnh","Số âm tiết","Thời lượng","Bắt đầu","Hình ảnh","Chuyển động / animation","Máy quay","Âm thanh","File ảnh"]
header(p,5,H)
for k,sh in enumerate(SHOTS):
    r=6+k; a,b=sh[0],sh[1]
    text=" ".join(sents[i-1][1] for i in range(a,b+1))
    reuse=f"canh_{k+1:03d}.png"; m=None
    if m:
        import glob,os
        f=[os.path.basename(x) for x in glob.glob(f"out/anh/{m.group(1)}_*.png")]; reuse=f[0] if f else reuse
    vals=[k+1,sents[a-1][0],f"{a}" if a==b else f"{a}–{b}",text,sh[2],
          f'=LEN(TRIM(D{r}))-LEN(SUBSTITUTE(TRIM(D{r})," ",""))+1',
          f"=F{r}/'Kịch bản v2'!$C$3*60/86400","=0" if k==0 else f"=H{r-1}+G{r-1}",
          sh[3],sh[4],sh[5],sh[6],reuse]
    for i,v in enumerate(vals,1):
        c=p.cell(r,i,v); c.font=body; c.alignment=wrap; c.border=bd
    p[f"G{r}"].number_format="[mm]:ss"; p[f"H{r}"].number_format="[mm]:ss"
    if sents[a-1][0]%2==0:
        for i in range(1,14): p.cell(r,i).fill=PatternFill("solid",fgColor="F3F6F8")
for col,w in zip("ABCDEFGHIJKLM",[6,6,8,60,9,8,9,8,45,34,16,18,22]): p.column_dimensions[col].width=w
p.freeze_panes="E6"
wb.save(os.path.join(P,NAME+" - Kich ban.xlsx"))

os.remove(os.path.join(P,"_tmp.xlsx"))
