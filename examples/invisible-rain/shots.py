# (câu_đầu, câu_cuối, cỡ cảnh, hình ảnh, chuyển động, máy quay, âm thanh)
# Không vẽ máu, vết thương; cái chết chỉ gợi bằng bọc bạt, bóng, đèn. Không có tư thế giơ tay thẳng.
SHOTS = [
# 1 
(1,2,'Toàn','Phố Tokyo mưa đêm, neon nhòe trên mặt đường ướt','Mưa rơi','Bay vào','Mưa'),
(3,4,'Trung','Cửa căn hộ có dây phong tỏa, biển vật chứng, đèn pin rọi','Đèn pin quét','Đẩy chậm','Mưa, cửa kẹt'),
(5,6,'Cận','Điện thoại bàn reo trong phòng ban chuyên án tối, đèn nháy','Đèn nháy','Cố định','Điện thoại reo'),
(7,8,'Trung','Reiko đứng trước bàn cấp trên Imaizumi, tờ giấy chữ YANAI bị gạch chéo','Gạch chéo','Đẩy vào','Im lặng'),
(9,9,'Toàn','Reiko đi một mình dưới mưa, ô đen, con phố dài','Đi bộ','Kéo lùi','Mưa, bước chân'),
# 2 
(10,12,'Trung','Người dẫn chuyện chào; phía sau phố mưa','Nói','Cố định','Mưa nhẹ'),
(13,14,'Trung','Kệ sách: Dâu Đêm, Linh hồn tội lỗi, Cơn mưa vô hình; nhãn Honda Tetsuya · 2009','Sách sáng','Đẩy chậm','Lật sách'),
(15,16,'Trung','Dải phim nhựa 2013 trong mưa; Reiko đối mặt tòa nhà sở cảnh sát','Phim chạy','Cố định','Mưa'),
# 3 
(17,19,'Trung','Biển cảnh báo vàng trong mưa; chữ SPOILER','Nhấp nháy','Cố định','Tích tắc'),
(20,22,'Trung','Người dẫn chuyện cầm sách, nhãn: nhạy cảm','Nói','Cố định','Mưa nhẹ'),
# 4 
(23,25,'Toàn','Căn hộ tối có dây phong tỏa, pháp y Kokuoku khám nghiệm bọc bạt, biển vật chứng','Đèn flash','Đẩy chậm','Mưa, máy ảnh'),
(26,27,'Trung','Ban chuyên án: tổ trọng án và phòng chống tội phạm có tổ chức ngồi hai bên bàn dài','Thảo luận','Cố định','Mưa ngoài cửa sổ'),
(28,29,'Trung','Bảng sơ đồ tập đoàn Ishido: hội Lục Long, các nhánh; Reiko chỉ tay','Sơ đồ hiện dần','Đẩy vào','Phấn'),
# 5 
(30,32,'Cận','Điện thoại reo, Yuda nghe máy, mặt sững lại','Nghe máy','Cố định','Điện thoại reo'),
(33,35,'Trung','Cấp trên Imaizumi nói với Reiko trong phòng kín, rèm kéo','Nói','Cố định','Đồng hồ'),
(36,37,'Cận','Tờ hồ sơ chữ YANAI bị đóng dấu đỏ, Reiko siết tay','Đóng dấu','Đẩy vào','Đóng dấu'),
# 6 
(38,41,'Trung','Người dẫn chuyện; ngã rẽ: bậc thang thăng tiến và con đường mưa tối','Nói','Cố định','Mưa nhẹ'),
(42,44,'Trung','Reiko đứng giữa ngã rẽ, nhìn hai phía','Quay đầu','Đẩy chậm','Mưa'),
# 7 
(45,47,'Trung','Kho hồ sơ bụi bặm, Reiko ghi chép dưới đèn bàn: tay phải cầm bút, tay trái giữ sổ','Lật hồ sơ','Đẩy chậm','Giấy lật, mưa'),
(48,50,'Cận','Tấm ảnh cũ một cô gái trẻ (Chie) trong khung','Ảnh sáng dần','Cố định','Mưa'),
(51,53,'Trung','Hành lang cũ chín năm trước: bóng người cha, khẩu súng chỉ gợi bằng bóng tối','Bóng run','Cố định','Tim đập'),
(54,56,'Trung','Kento trẻ đứng một mình trước cửa sở cảnh sát đóng kín','Mưa rơi','Kéo lùi','Mưa'),
# 8 
(57,58,'Toàn','Đêm mưa, xe đen đỗ bên đường, chớp trắng gợi phát súng','Chớp','Cố định','Tiếng súng xa, mưa'),
(59,60,'Trung','Đèn xe cảnh sát đỏ xanh, dây phong tỏa quanh xe','Đèn nháy','Đẩy chậm','Còi'),
(61,62,'Cận','Sợi chỉ đỏ nối hai tấm ảnh nạn nhân trên bảng','Chỉ kéo','Đẩy vào','Mưa'),
# 9 
(63,66,'Trung','Người dẫn chuyện; mưa rơi trên ô trong suốt','Nói','Cố định','Mưa'),
(67,70,'Trung','Tờ hồ sơ loang vết nước dần dần','Loang','Cố định','Mưa'),
(71,73,'Toàn','Phố Tokyo tháng sáu mưa phùn, cửa kính mờ hơi nước','Mưa','Bay vào','Mưa'),
# 10 
(74,76,'Toàn','Quán bar nhỏ trong mưa, đèn vàng; Reiko bước vào, gấp ô','Đi vào','Đẩy chậm','Mưa, cửa'),
(77,78,'Trung','Reiko và Makita ngồi cạnh quầy, hai ly rượu, nói chuyện','Nói','Cố định','Ly chạm'),
(79,80,'Cận','Makita lộ huy hiệu tập đoàn Ishido trên ve áo; Reiko sững người','Sững','Đẩy vào','Mưa'),
# 11 
(81,83,'Trung','Reiko và Makita đứng dưới chung một chiếc ô ở góc phố','Mưa','Cố định','Mưa'),
(84,86,'Trung','Reiko gọi điện cho Makita ở hành lang vắng','Nghe máy','Cố định','Mưa'),
(87,88,'Toàn','Reiko đi một mình dưới mưa; phía sau cửa sổ ban chuyên án sáng đèn có Kikuta','Đi bộ','Kéo lùi','Mưa, bước chân'),
# 12 
(89,91,'Trung','Người dẫn chuyện; hình chia đôi: Reiko ánh xanh lạnh, Makita ánh vàng ấm','Nói','Cố định','Mưa'),
(92,94,'Trung','Hai bóng người đứng hai bên một vạch kẻ luật pháp, mưa giữa','Mưa','Cố định','Mưa'),
# 13 
(95,97,'Trung','Kikuta ở hành lang ban chuyên án nhìn theo Reiko đi ra','Nhìn theo','Cố định','Bước chân'),
(98,99,'Trung','Kikuta cầm chiếc ô chưa kịp đưa, Reiko đã đi khuất','Cúi đầu','Kéo lùi','Mưa xa'),
(100,101,'Trung','Tổ trọng án ngồi họp, chiếc ghế của Reiko trống','Ghế trống','Đẩy chậm','Đồng hồ'),
# 14 
(102,104,'Trung','Người dẫn chuyện; chiếc ô che một người, người kia đứng ngoài mưa','Nói','Cố định','Mưa nhẹ'),
(105,107,'Trung','Gia đình ngồi bàn ăn, một người giấu lá thư sau lưng','Giấu','Cố định','Mưa nhẹ'),
(108,110,'Trung','Hai bàn tay cùng nâng một chiếc ô','Nâng','Đẩy chậm','Mưa nhẹ'),
# 15 
(111,113,'Cận','Khẩu súng trong túi vật chứng dưới đèn huỳnh quang','Đèn rung','Đẩy vào','Đèn huỳnh quang'),
(114,115,'Trung','Bảng chuyên án dán ảnh Kento với dấu hỏi đỏ; Reiko nhíu mày ghi chép','Dấu hỏi','Cố định','Mưa'),
# 16 
(116,118,'Trung','Kento gặp Makita trong phòng tối, đưa tấm ảnh cô em gái','Đưa ảnh','Cố định','Mưa'),
(119,121,'Trung','Makita nói với Kawakami; Kawakami gật đầu, đội mũ đi ra','Gật đầu','Cố định','Cửa'),
(122,124,'Trung','Sơ đồ chỉ đỏ: Kento → Makita → Kawakami → Kobayashi, Fujimoto','Chỉ kéo','Đẩy vào','Tim đập'),
# 17 
(125,127,'Toàn','Đêm mưa vây bắt: đèn xe cảnh sát đỏ xanh, Kikuta và Reiko chạy tới','Chạy','Cố định','Còi, mưa'),
(128,130,'Trung','Kawakami bị còng tay, Makita ngã xuống, Reiko quỳ bên (không máu)','Ngã','Đẩy chậm','Còi'),
(131,132,'Toàn','Hành lang bệnh viện trắng, Reiko ngồi một mình trên ghế','Đèn','Kéo lùi','Bước chân'),
(133,134,'Trung','Reiko cúi đầu dưới ánh đèn trắng lạnh','Run','Cố định','Im lặng'),
# 18 
(135,137,'Trung','Phòng họp báo trống, dãy ghế, micro tắt; lãnh đạo cúi đầu','Cúi','Cố định','Máy ảnh'),
(138,139,'Trung','Reiko ôm thùng giấy rời văn phòng, bàn làm việc trống','Đi ra','Kéo lùi','Mưa tạnh dần'),
# 19 
(140,143,'Trung','Người dẫn chuyện; tòa nhà lớn có vết nứt rỉ nước','Nói','Cố định','Mưa rỉ'),
(144,147,'Trung','Chuỗi domino đổ: hồ sơ đóng → hận thù → báo thù → âm mưu','Đổ','Cố định','Lách cách'),
(148,150,'Trung','Những người mặc vest quay lưng, mỗi người cầm một con dấu','Quay lưng','Đẩy chậm','Đóng dấu'),
# 20 
(151,153,'Trung','Người dẫn chuyện; Reiko trưởng thành và bóng Reiko 17 tuổi đứng song song trong mưa','Nói','Cố định','Mưa nhẹ'),
(154,156,'Trung','Reiko nhìn ảnh Kento, bàn tay chạm khung ảnh','Chạm','Đẩy vào','Mưa nhẹ'),
# 21 
(157,159,'Trung','Người dẫn chuyện; tấm gương: Reiko một bên, Makita bên kia','Nói','Cố định','Mưa'),
(160,162,'Trung','Makita và thuộc hạ cúi chào; Reiko và tổ trọng án đứng đối diện','Cúi chào','Cố định','Mưa'),
(163,165,'Trung','Kawakami đứng trong bóng tối sau lưng Makita','Bóng','Đẩy chậm','Tim đập'),
(166,167,'Trung','Chiếc ô đen nằm lại trên phố mưa','Mưa','Kéo lùi','Mưa'),
# 22 
(168,171,'Trung','Người dẫn chuyện; Kikuta đứng ngoài hiên cầm ô chờ','Nói','Cố định','Mưa'),
(172,174,'Trung','Kikuta và Reiko đi cạnh nhau, Kikuta che ô cho cô','Đi bộ','Kéo lùi','Mưa'),
# 23 
(175,177,'Trung','Người dẫn chuyện; kệ sách cả loạt, cuốn thứ tư sáng lên','Nói','Cố định','Lật sách'),
(178,180,'Trung','Dải phim nhựa trong mưa xám','Phim chạy','Cố định','Máy chiếu'),
(181,183,'Trung','Ba cuốn sách theo thứ tự: Dâu Đêm, Linh hồn tội lỗi, …, Cơn mưa vô hình','Sáng dần','Đẩy chậm','Lật sách'),
# 24 
(184,186,'Toàn','Reiko đứng dưới mái hiên khi mưa tạnh, trời hửng sáng','Mưa tạnh','Kéo lùi','Mưa tạnh, chim'),
(187,188,'Trung','Chiếc ô khép lại, Reiko bước ra phố','Đi','Cố định','Chim sáng'),
(189,190,'Trung','Người dẫn chuyện chào tạm biệt; chữ Hẹn gặp lại','Nói','Cố định','Chim sáng'),
]
