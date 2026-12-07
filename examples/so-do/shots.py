# (câu_đầu, câu_cuối, cỡ cảnh, hình ảnh, chuyển động, máy quay, âm thanh)
SHOTS = [
# 1 Hook
(1,1,"Trung","Xuân Tóc Đỏ tóc đỏ hoe, ôm chồng báo, lọ thuốc, rổ banh","Chớp mắt, cười khẩy","Đẩy chậm","Tiếng phố"),
(2,2,"Trung","Lỗ khóa phòng thay đồ, bóng Xuân dán mắt nhìn","Xuân nghiêng người","Cố định","Không"),
(3,3,"Toàn","Các danh hiệu bay quanh Xuân: đốc tờ, giáo sư, nhà cải cách, anh hùng cứu quốc","Chữ xoay","Kéo lùi","Hò reo"),
(4,6,"Cận","Chân dung Xuân Tóc Đỏ, tay cầm lá số đỏ","Chớp mắt","Đẩy chậm","Không"),
(7,8,"Toàn","Sân khấu lập thể, đám đông vỗ tay, Xuân đứng giữa ánh đèn","Đám đông","Kéo lùi","Vỗ tay"),
(9,9,"Chèn chữ","Gặp thời hay cả xã hội đáng cười?","Chữ rung","Cố định","Không"),
(10,10,"Toàn","Phố Hà Nội thập niên 1930: tàu điện, biển hiệu Âu hóa, tựa SỐ ĐỎ","Tàu điện chạy","Bay vào","Chuông tàu điện"),
# 2 Tác giả
(11,12,"Toàn","Cuốn sách Số đỏ mở, logo kênh","Trang lật","Cố định","Không"),
(13,14,"Trung","Phố Hà Nội cũ, chàng trai gầy ôm chồng giấy tờ (hình bóng, không vẽ chân dung thật)","Bước đi","Lia theo","Tiếng phố"),
(15,15,"Toàn","Những trang phóng sự bay: cờ bạc, kỹ nghệ lấy Tây, Lục xì","Trang bay","Cố định","Lật giấy"),
(16,17,"Trung","Bốn cuốn sách năm 1936; tờ Hà Nội báo","Sách xếp lần lượt","Cố định","Không"),
(18,18,"Toàn","Ngọn đèn dầu tắt dần trên bàn viết; chữ 1912 – 1939","Đèn lụi","Kéo lùi","Không"),
(19,21,"Trung","Mặt nạ cười lập thể, sau lưng là bóng mặt nạ khóc","Mặt nạ xoay","Đẩy chậm","Không"),
# 3 Thằng nhặt banh
(22,24,"Toàn","Sân quần vợt có hàng rào ruối, hai người Pháp đánh banh, khán đài","Banh bay","Lia ngang","Banh nảy"),
(25,25,"Trung","Xuân cầm rổ banh bên lưới","Chớp mắt","Cố định","Banh nảy"),
(26,27,"Toàn","Các nghề vặt: bán báo, bán lạc, rao thuốc bằng loa, đeo mặt nạ trên ô tô","Các khung đổi","Cố định","Tiếng rao"),
(28,29,"Trung","Xuân bị hai cảnh sát giữ tay, đầm Pháp giận dữ","Xuân giãy","Cố định","Không"),
# 4 Bà Phó Đoan
(30,31,"Trung","Bà Phó Đoan áo tân thời, cầm ô, đứng trước sở cẩm","Bà phe phẩy","Đẩy chậm","Không"),
(32,33,"Trung","Bà Phó Đoan dắt Xuân đến tiệm may","Bước đi","Lia theo","Không"),
# 5 Bình: lòng thương người
(34,35,"Chèn chữ","\"Lòng thương người của bà Phó Đoan\" như tên chương cũ","Chữ hiện","Cố định","Không"),
(36,37,"Trung","Bà Phó Đoan nhìn Xuân, trái tim nhỏ bay quanh","Chớp mắt","Đẩy chậm","Không"),
(38,41,"Trung","Tấm biển 'Hội từ thiện' với chữ 'tiết hạnh' bong tróc","Mảng bong ra","Cố định","Không"),
(42,44,"Cận","Xuân cười khẩy, nháy mắt","Nháy mắt","Đẩy chậm","Không"),
# 6 Tiệm may
(45,45,"Toàn","Tiệm may Âu hóa với ma nơ canh và biển tên mốt áo","Ma nơ canh xoay","Lia ngang","Không"),
(46,47,"Trung","Văn Minh và ông TYPN bên bàn vẽ mẫu áo","Gật gù","Cố định","Không"),
(48,50,"Trung","Xuân đứng quầy nói như máy, khách nghe say sưa","Miệng mấp máy","Đẩy chậm","Không"),
# 7 Bình: văn minh rởm
(51,53,"Toàn","Ma nơ canh khoác áo 'Văn minh', bên trong rỗng","Chữ bay","Cố định","Không"),
(54,55,"Trung","Ông TYPN giữ vợ trong lồng chim, tay kia giơ bản vẽ áo hở","Lồng lắc","Cố định","Không"),
(56,58,"Trung","Xuân mặc vừa chiếc áo 'văn minh'","Xuân xoay người","Kéo lùi","Không"),
# 8 Gia đình cụ cố Hồng
(59,60,"Trung","Cụ cố Hồng nằm bên bàn đèn thuốc phiện","Khói thuốc","Đẩy chậm","Không"),
(61,61,"Trung","Cụ cố Tổ nằm liệt, con cháu đứng sau rèm","Thở","Cố định","Không"),
(62,63,"Trung","Cô Tuyết áo tân thời; cậu Tú Tân với máy ảnh","Tú Tân bấm máy","Cố định","Tiếng máy ảnh"),
(64,64,"Trung","Ông Phán với đôi sừng vô hình nét đứt","Chớp mắt","Đẩy chậm","Không"),
# 9 Đốc tờ Xuân
(65,66,"Trung","Đốc tờ Trực Ngôn đeo kính khám cụ cố Hồng","Ống nghe","Cố định","Không"),
(67,68,"Trung","Xuân nói thao thao, cả nhà kinh ngạc","Miệng mấp máy","Đẩy chậm","Xì xào"),
(69,71,"Trung","Đốc tờ bắt tay Xuân như đồng nghiệp; chữ 'đốc tờ Xuân'","Bắt tay","Cố định","Không"),
# 10 Bình: đám đông tự lừa mình
(72,74,"Toàn","Đám đông dán nhãn lên Xuân","Nhãn bay","Cố định","Xì xào"),
(75,77,"Toàn","Sân khấu trống, Xuân bước lên, khán giả vỗ tay","Vỗ tay","Kéo lùi","Vỗ tay"),
(78,79,"Toàn","Đám đông hiện đại cách điệu giơ điện thoại","Đèn nháy","Lia ngang","Không"),
# 11 Phật giáo
(80,82,"Toàn","Sân chùa, nhà sư Tăng Phú béo cười, Xuân chắp tay","Chắp tay","Cố định","Chuông chùa"),
(83,84,"Trung","Nhà bà Phó Đoan: Xuân trông cậu Phước, bà Phó Đoan hài lòng","Gật gù","Cố định","Không"),
# 12 Cái chết cụ cố Tổ
(85,86,"Trung","Xuân nói bô bô trong phòng, cụ cố Tổ trên giường","Miệng mở to","Đẩy nhanh","Không"),
(87,88,"Trung","Con cháu quay đi giấu nụ cười","Cười","Cố định","Không"),
(89,91,"Đặc tả","Tờ chúc thư với con dấu đỏ","Giấy lật","Đẩy chậm","Không"),
# 13 Hạnh phúc của một tang gia
(92,93,"Chèn chữ","Chương XV – Hạnh phúc của một tang gia","Chữ hiện","Cố định","Không"),
(94,95,"Trung","Cụ cố Hồng mặc xô gai mếu máo; vợ chồng Văn Minh mỉm cười","Mếu máo","Cố định","Không"),
(96,98,"Toàn","Tuyết mặc áo Ngây thơ, Tú Tân chụp ảnh, ông Phán đếm tiền","Tú Tân bấm máy","Lia ngang","Tiếng máy ảnh"),
(99,100,"Toàn","Đám ma linh đình: kèn ta, kèn Tây, lọng, câu đối, hai cảnh sát","Đoàn đi","Lia theo","Kèn"),
(101,101,"Toàn","Bạn bè cô Tuyết đi đưa đám như trẩy hội","Cười nói","Lia theo","Kèn, cười nói"),
# 14 Hạ huyệt
(102,104,"Trung","Xuân đến chậm với vòng hoa lớn, xe có lọng; Tuyết nhìn biết ơn","Xuân vẫy tay","Cố định","Không"),
(105,107,"Trung","Bên huyệt: ông Phán gục khóc, tay luồn ra sau dúi tờ bạc vào tay Xuân","Ông Phán rung vai","Đẩy chậm","Khóc giả"),
# 15 Bình: đôi sừng có giá
(108,110,"Trung","Ông Phán đội sừng hươu nét đứt, trên sừng treo đồng bạc","Đồng bạc lắc","Đẩy chậm","Tiếng đồng bạc"),
(111,113,"Đặc tả","Tờ năm đồng gấp tư trong lòng bàn tay Xuân","Tay nắm lại","Đẩy chậm","Không"),
(114,115,"Trung","Ông Phán vừa khóc vừa đếm tiền","Rung vai","Cố định","Không"),
# 16 Bình: khóc và cười
(116,117,"Toàn","Sân khấu với quan tài, khán giả vỗ tay","Vỗ tay","Kéo lùi","Không"),
(118,119,"Trung","Người khóc trước máy ảnh, Tú Tân chụp","Bấm máy","Cố định","Tiếng máy ảnh"),
(120,122,"Toàn","Mặt nạ nửa khóc nửa cười, phía sau tờ bạc năm đồng","Mặt nạ xoay","Đẩy chậm","Không"),
(123,124,"Toàn","Cả gia đình đeo mặt nạ đứng thành hàng","Đứng yên","Kéo lùi","Không"),
# 17 Giải quần vợt
(125,126,"Toàn","Sân quần trang hoàng cờ hoa, khán đài có vua Xiêm","Cờ bay","Lia ngang","Tiếng đám đông"),
(127,128,"Trung","Xuân cầm vợt ra sân, ngực ưỡn","Vung vợt","Cố định","Không"),
(129,130,"Trung","Hai danh thủ bị cảnh sát giải đi","Bước đi","Lia theo","Không"),
(131,131,"Toàn","Xuân và quán quân Xiêm hai bên lưới","Đứng thủ thế","Cố định","Không"),
# 18 Xuân cứu quốc
(132,133,"Toàn","Xuân đập banh, đám đông cổ vũ","Vung vợt","Lia ngang","Banh nảy, hò reo"),
(134,135,"Trung","Quan chức ghé tai Xuân thì thầm 'phải thua'","Thì thầm","Đẩy chậm","Không"),
(136,136,"Trung","Xuân đánh hỏng, buông vợt","Buông tay","Cố định","Tiếng la ó"),
(137,138,"Trung","Xuân đọc diễn văn trên bục, đám đông đổi từ la ó sang tung hô","Tay vung","Đẩy chậm","Hò reo"),
(139,141,"Toàn","Vua Xiêm và quan Tây vỗ tay; các hội đoàn giơ giấy mời","Vỗ tay","Lia ngang","Vỗ tay"),
(142,143,"Toàn","Xuân được công kênh, cô Tuyết đứng chờ","Công kênh","Kéo lùi","Hò reo"),
# 19 Bình: đám đông đổi màu
(144,147,"Toàn","Đám đông lập thể đổi màu đỏ sang vàng","Màu đổi","Cố định","La ó rồi hò reo"),
(148,149,"Toàn","Loa phóng thanh lớn chỉ hướng cho đám đông","Loa rung","Cố định","Không"),
(150,151,"Trung","Xuân cầm loa rao như ngày xưa","Miệng mở","Đẩy chậm","Tiếng rao"),
(152,153,"Toàn","Sân quần biến thành sân khấu hiện đại với màn hình","Đèn nháy","Kéo lùi","Không"),
# 20 Bình: Xuân có phải kẻ ác
(154,157,"Cận","Xuân ngơ ngác giữa ánh đèn","Chớp mắt","Đẩy chậm","Không"),
(158,158,"Trung","Cậu bé tóc đỏ lang thang đường phố, bám vào cái phao","Bước đi","Lia theo","Không"),
(159,161,"Trung","Xuân cầm tấm gương lớn","Gương lóe","Cố định","Không"),
(162,164,"Toàn","Ba khung trong gương: tiệm may, nhà cụ Hồng, sân quần","Khung sáng lần lượt","Cố định","Không"),
(165,166,"Toàn","Tấm gương phản chiếu cả xã hội","Gương rung","Kéo lùi","Không"),
# 21 Biết rồi khổ lắm nói mãi
(167,168,"Trung","Cụ cố Hồng nằm bàn đèn, câu nói lặp như sóng","Khói","Đẩy chậm","Không"),
(169,173,"Chèn chữ","Biết rồi / Khổ lắm / Nói mãi","Từng chữ hiện","Cố định","Không"),
(174,176,"Toàn","Ông già nằm trên đống của cải, bàn đèn thuốc phiện","Khói","Kéo lùi","Không"),
# 22 Cái giá của tiếng cười
(177,178,"Toàn","Hà Nội thập niên 1930 với cờ thể thao, biển Âu hóa","Cờ bay","Lia ngang","Không"),
(179,180,"Toàn","Cuốn sách Số đỏ phủ bụi trong kho tối","Bụi rơi","Đẩy chậm","Không"),
(181,182,"Toàn","Cuốn sách được mở ra, ánh sáng tỏa","Ánh sáng","Kéo lùi","Không"),
# 23 Gặp thời hay xã hội
(183,184,"Chèn chữ","Gặp thời hay cả xã hội đáng cười?","Chữ rung","Cố định","Không"),
(185,187,"Toàn","Cánh cửa mở, lá số đỏ bay qua","Cửa mở","Đẩy chậm","Không"),
(188,188,"Toàn","Cầu thang danh hiệu, đám đông đẩy Xuân lên","Xuân bước lên","Ngửa máy","Không"),
(189,190,"Trung","Hai Xuân: một Xuân nhặt banh bình thường, một Xuân trên đỉnh","Chớp mắt","Cố định","Không"),
# 24 Kết
(191,193,"Toàn","Phố Hà Nội hôm nay cách điệu, những gương mặt quen","Người qua lại","Lia ngang","Tiếng phố"),
(194,195,"Toàn","Khán đài với bà Phó Đoan, TYPN, cụ Hồng và một ghế trống cho người xem","Vỗ tay","Kéo lùi","Không"),
(196,200,"Chèn chữ","Nút đăng ký, câu hỏi bình luận, tập sau: Trúng số độc đắc","Nút nhấp nháy","Cố định","Không"),
(201,201,"Toàn","Xuân dưới ánh đèn cầm lá số đỏ, khán đài trống dần","Đèn tắt dần","Kéo lùi, tối dần","Vỗ tay tắt dần"),
]
