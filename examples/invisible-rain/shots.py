# (câu_đầu, câu_cuối, cỡ cảnh, hình ảnh, chuyển động, máy quay, âm thanh)
# Không vẽ máu, vết thương; cái chết chỉ gợi bằng bọc bạt, bóng, đèn. Không có tư thế giơ tay thẳng.
SHOTS = [
# 1 
(1,2,'Toàn','Phố Tokyo mưa đêm, neon nhòe trên mặt đường ướt','Mưa rơi','Bay vào','Mưa'),
(3,4,'Trung','Hành lang chung cư: cửa 305 dán băng phong tỏa; Reiko ghi chép, Kikuta rọi đèn pin','Đèn pin quét','Đẩy chậm','Mưa, cửa kẹt'),
(5,6,'Cận','Điện thoại bàn reo trong ban chuyên án tối, đèn nháy','Đèn nháy','Cố định','Điện thoại reo'),
(7,8,'Trung','Reiko đứng trước bàn Imaizumi, tờ hồ sơ YANAI bị gạch đỏ','Gạch chéo','Đẩy vào','Im lặng'),
(9,9,'Toàn','Reiko đi một mình dưới mưa, ô đen, con phố dài','Đi bộ','Kéo lùi','Mưa, bước chân'),
# 2 
(10,11,'Trung','Người dẫn chuyện chào; phía sau phố mưa','Nói','Cố định','Mưa nhẹ'),
(12,13,'Trung','Kệ sách: Dâu Đêm, Linh hồn tội lỗi, Cơn mưa vô hình; nhãn Honda Tetsuya · 2009','Sách sáng','Đẩy chậm','Lật sách'),
(14,15,'Trung','Dải phim nhựa 2013 trong mưa','Phim chạy','Cố định','Máy chiếu'),
(16,17,'Trung','Reiko đối mặt tòa nhà sở cảnh sát khổng lồ','Mưa','Kéo lùi','Mưa'),
# 3 
(18,19,'Trung','Biển cảnh báo vàng trong mưa; chữ SPOILER','Nhấp nháy','Cố định','Tích tắc'),
(20,21,'Trung','Người dẫn chuyện cầm sách; nhãn: nhạy cảm','Nói','Cố định','Mưa nhẹ'),
(22,23,'Trung','Người dẫn chuyện; ô bình luận','Nói','Cố định','Mưa nhẹ'),
# 4 
(24,25,'Trung','Người dẫn chuyện; dòng thời gian sự kiện','Nói','Cố định','Mưa nhẹ'),
(26,27,'Trung','Sơ đồ tầng lớp tập đoàn Ishido: Ishido → các hội → hội Lục Long → Kobayashi','Sơ đồ hiện dần','Đẩy vào','Phấn'),
(28,29,'Toàn','Căn hộ tối có dây phong tỏa, pháp y Kokuoku khám nghiệm bọc bạt, biển vật chứng','Đèn flash','Đẩy chậm','Mưa, máy ảnh'),
(30,30,'Cận','Biển vật chứng và vết dao lộn xộn trên tường (chỉ gợi bằng vạch phấn)','Đèn pin','Cố định','Mưa'),
# 5 
(31,32,'Trung','Ban chuyên án: tổ trọng án và phòng chống tội phạm có tổ chức ngồi hai bên bàn dài','Thảo luận','Cố định','Mưa ngoài cửa sổ'),
(33,34,'Trung','Một bên bàn cờ quyền lực các phe xã hội đen; một bên Reiko cầm ảnh nạn nhân','Di quân cờ','Đẩy chậm','Lách cách'),
(35,36,'Trung','Tổ Himekawa: Kikuta, Ishikura, Yuda đi hỏi han trên phố mưa','Đi bộ','Kéo lùi','Mưa, bước chân'),
# 6 
(37,38,'Cận','Điện thoại reo, Yuda nghe máy, ghi tên YANAI KENTO','Nghe máy','Cố định','Điện thoại reo'),
(39,40,'Trung','Imaizumi nói với Reiko trong phòng kín, rèm kéo','Nói','Cố định','Đồng hồ'),
(41,42,'Cận','Tờ hồ sơ YANAI bị đóng dấu đỏ; Reiko siết tay','Đóng dấu','Đẩy vào','Đóng dấu'),
(43,44,'Trung','Reiko nhìn lên các tầng trên của sở cảnh sát, cửa sổ tối','Nhìn lên','Bay lên','Mưa'),
# 7 
(45,47,'Trung','Người dẫn chuyện; kẻ phạm tội xóa dấu vết','Nói','Cố định','Mưa nhẹ'),
(48,49,'Trung','Người dẫn chuyện; ngã rẽ: bậc thang thăng tiến và con đường mưa tối','Nói','Cố định','Mưa nhẹ'),
(50,51,'Trung','Reiko đứng giữa ngã rẽ, bước về phía con đường mưa','Bước đi','Đẩy chậm','Mưa'),
# 8 
(52,53,'Trung','Kho hồ sơ bụi bặm, Reiko ghi chép dưới đèn bàn: tay phải bút, tay trái sổ','Lật hồ sơ','Đẩy chậm','Giấy lật, mưa'),
(54,55,'Cận','Tấm ảnh cũ Chie trong khung; nhãn: 9 năm trước','Ảnh sáng dần','Cố định','Mưa'),
(56,57,'Trung','Chie và Kobayashi trẻ dọn đến căn hộ nhỏ (hồi tưởng, màu sepia)','Xách vali','Cố định','Mưa nhẹ'),
(58,59,'Trung','Phòng thẩm vấn: người cha Atsushi cúi đầu, cảnh sát hỏi dồn (hồi tưởng)','Cúi đầu','Đẩy chậm','Đồng hồ'),
(60,61,'Trung','Hành lang đồn cảnh sát: bóng người cha, khẩu súng chỉ gợi bằng bóng; hồ sơ đóng lại','Bóng run','Cố định','Tim đập'),
# 9 
(62,63,'Trung','Reiko ghép các mảnh ảnh trên bàn','Ghép ảnh','Đẩy vào','Giấy'),
(64,65,'Trung','Sơ đồ chỉ đỏ: Chie, Kobayashi, người cha, Kento','Chỉ kéo','Cố định','Tim đập'),
(66,67,'Trung','Phóng viên với máy ảnh vây quanh tòa án (tưởng tượng)','Đèn flash','Cố định','Máy ảnh'),
(68,68,'Trung','Ban lãnh đạo ngồi quanh bàn, quay mặt đi','Quay mặt','Kéo lùi','Im lặng'),
# 10 
(69,70,'Trung','Reiko quyết định: đóng sổ, đứng dậy rời bàn','Đứng dậy','Cố định','Ghế'),
(71,72,'Trung','Ban ngày: Reiko trong ban chuyên án cùng tổ','Họp','Cố định','Mưa ngoài cửa sổ'),
(73,74,'Toàn','Ban đêm: Reiko một mình dưới ô hỏi một người bán hàng trên phố mưa','Hỏi','Kéo lùi','Mưa'),
(75,75,'Trung','Reiko đứng rình dưới mái hiên nhìn sang căn phòng tối','Chờ','Đẩy chậm','Mưa'),
# 11 
(76,77,'Trung','Kento trẻ đứng trước mộ chị và cha trong mưa','Cúi đầu','Cố định','Mưa'),
(78,79,'Trung','Kobayashi đi giữa đám đàn em băng đảng, Kento đứng xa nhìn','Đi','Cố định','Mưa'),
(80,81,'Trung','Căn phòng nhỏ đầy máy bộ đàm, Kento đeo tai nghe trước màn hình xanh','Rè sóng','Đẩy chậm','Tiếng rè bộ đàm'),
(82,83,'Trung','Kento đưa phong bì thông tin cho người của băng đảng','Đưa phong bì','Cố định','Mưa'),
# 12 
(84,86,'Trung','Makita mua tin từ Kento ở quán vắng, đưa tiền','Đưa tiền','Cố định','Mưa, ly chạm'),
(87,89,'Cận','Makita nhìn Kento, ánh mắt trầm','Nhìn','Đẩy vào','Mưa'),
(90,92,'Trung','Kento đẩy tấm ảnh Chie qua bàn; Makita im lặng gật đầu','Đẩy ảnh','Cố định','Tim đập'),
# 13 
(93,95,'Trung','Người dẫn chuyện; mưa trên ô trong suốt','Nói','Cố định','Mưa'),
(96,98,'Trung','Tờ hồ sơ loang vết nước dần dần','Loang','Cố định','Mưa'),
(99,101,'Toàn','Phố Tokyo mùa mưa, ô cửa kính mờ hơi nước','Mưa','Bay vào','Mưa'),
# 14 
(102,104,'Toàn','Reiko bước vào quán bar nhỏ đêm mưa, gấp ô','Đi vào','Đẩy chậm','Mưa, cửa'),
(105,107,'Trung','Reiko và Makita ngồi ghế quầy, mỗi người cầm một tách','Nói','Cố định','Ly chạm'),
(108,109,'Cận','Huy hiệu tập đoàn Ishido trên ve áo Makita; Reiko sững người','Sững','Đẩy vào','Mưa'),
# 15 
(110,111,'Toàn','Đêm mưa, xe đen đỗ bên đường, chớp trắng gợi phát súng','Chớp','Cố định','Tiếng súng xa, mưa'),
(112,113,'Trung','Đèn xe cảnh sát đỏ xanh, dây phong tỏa quanh xe','Đèn nháy','Đẩy chậm','Còi'),
(114,115,'Cận','Sợi chỉ đỏ nối hai tấm ảnh nạn nhân trên bảng','Chỉ kéo','Đẩy vào','Mưa'),
# 16 
(116,118,'Trung','Reiko đứng trước điện thoại, ngón tay ngập ngừng','Ngập ngừng','Cố định','Mưa'),
(119,121,'Trung','Reiko và Makita chạy qua phố mưa dưới chung một chiếc ô','Chạy','Kéo lùi','Mưa, bước chân'),
(122,124,'Toàn','Sợi dây căng giữa hai tòa nhà, Reiko đi trên dây trong mưa','Lắc lư','Cố định','Gió'),
# 17 
(125,126,'Trung','Người dẫn chuyện; hình chia đôi: Reiko ánh xanh lạnh, Makita ánh vàng ấm','Nói','Cố định','Mưa'),
(127,128,'Trung','Hai bóng người đứng hai bên một vạch kẻ luật pháp, mưa giữa','Mưa','Cố định','Mưa'),
(129,130,'Trung','Hai người cô đơn quay lưng về phía thành phố','Mưa','Kéo lùi','Mưa'),
# 18 
(131,133,'Trung','Kikuta ở hành lang ban chuyên án nhìn theo Reiko đi ra','Nhìn theo','Cố định','Bước chân'),
(134,135,'Trung','Kikuta cầm chiếc ô chưa kịp đưa, Reiko đã đi khuất','Cúi đầu','Kéo lùi','Mưa xa'),
(136,137,'Trung','Ba người: Kikuta bên trái, Reiko giữa, bóng Makita bên phải','Mưa','Cố định','Mưa'),
# 19 
(138,139,'Toàn','Reiko chạy lên cầu thang chung cư cũ trong mưa','Chạy','Bay lên','Bước chân, mưa'),
(140,141,'Trung','Cửa phòng Kento hé mở, đèn bàn còn sáng, bộ đàm im lặng; Reiko sững ở cửa (không thi thể)','Sững','Đẩy chậm','Im lặng'),
(142,143,'Trung','Ban lãnh đạo gật gù đóng hai tập hồ sơ cùng lúc','Đóng hồ sơ','Cố định','Đóng dấu'),
(144,145,'Cận','Reiko nhíu mày, lắc đầu','Lắc đầu','Đẩy vào','Mưa'),
# 20 
(146,147,'Trung','Reiko viết hai tên Kobayashi và Fujimoto, gạch nối với dấu hỏi','Viết','Cố định','Bút'),
(148,149,'Trung','Bãi đỗ xe ngầm: Reiko và Makita đối diện dưới đèn huỳnh quang','Nói','Cố định','Đèn rè'),
(150,151,'Cận','Makita sững sờ khi nghe tin Kento chết','Sững','Đẩy vào','Tim đập'),
# 21 
(152,154,'Trung','Makita nói với Kawakami trong văn phòng tối; Kawakami cúi chào','Cúi chào','Cố định','Mưa'),
(155,157,'Trung','Kawakami đưa phong bì cho sát thủ Itō trong hẻm','Đưa','Cố định','Mưa'),
(158,159,'Trung','Kawakami một mình nhìn ảnh Makita, ánh mắt tôn sùng','Nhìn','Đẩy chậm','Tim đập'),
(160,161,'Trung','Sơ đồ chỉ đỏ: Kento → Makita → Kawakami → Itō → Kobayashi; Kawakami → Fujimoto; Kawakami → Kento','Chỉ kéo','Đẩy vào','Tim đập'),
(162,163,'Cận','Itō đeo găng tay bước vào hành lang tối','Bước','Cố định','Bước chân'),
# 22 
(164,166,'Trung','Hồ sơ cũ mở lại, ảnh Chie và Kobayashi','Lật','Cố định','Giấy'),
(167,168,'Trung','Ảnh gia đình Yanai bị xé đôi trong mưa','Xé','Cố định','Mưa'),
(169,170,'Trung','Bóng Kobayashi trẻ quay lưng bước đi trong mưa','Bước đi','Kéo lùi','Mưa'),
# 23 
(171,173,'Toàn','Đêm mưa trên phố: Reiko và Makita đối mặt; Kawakami và Itō bước tới','Bước tới','Cố định','Mưa'),
(174,175,'Trung','Itō lao tới, Makita chắn trước Reiko (không máu)','Lao tới','Đẩy vào','Tim đập'),
(176,177,'Trung','Makita khuỵu gối; Reiko quỳ đỡ vai; Kikuta còng Kawakami','Ngã','Cố định','Còi, mưa'),
(178,179,'Toàn','Hành lang bệnh viện trắng, Reiko ngồi một mình trên ghế','Đèn','Kéo lùi','Bước chân'),
# 24 
(180,182,'Trung','Phòng họp báo: lãnh đạo cúi đầu trước micro, đèn flash','Cúi','Cố định','Máy ảnh'),
(183,184,'Trung','Reiko ôm thùng giấy rời văn phòng, bàn làm việc trống','Đi ra','Kéo lùi','Mưa tạnh dần'),
(185,186,'Trung','Reiko đứng nhìn mưa qua cửa kính, phố đêm lấp lánh','Mưa','Đẩy chậm','Mưa'),
# 25 
(187,189,'Trung','Người dẫn chuyện; chiếc ô che một người, người kia đứng ngoài mưa','Nói','Cố định','Mưa nhẹ'),
(190,191,'Trung','Reiko và cấp trên: hai người cùng giữ một bí mật, đặt cạnh nhau','Song song','Cố định','Mưa nhẹ'),
(192,193,'Trung','Hai bàn tay cùng nâng một chiếc ô','Nâng','Đẩy chậm','Mưa nhẹ'),
# 26 
(194,198,'Trung','Người dẫn chuyện; tòa nhà lớn có vết nứt rỉ nước','Nói','Cố định','Mưa rỉ'),
(199,202,'Trung','Chuỗi domino đổ: hồ sơ đóng → hận thù → báo thù → âm mưu → những cái chết','Đổ','Cố định','Lách cách'),
(203,206,'Trung','Những người mặc vest quay lưng, mỗi người cầm một con dấu','Quay lưng','Đẩy chậm','Đóng dấu'),
# 27 
(207,209,'Trung','Người dẫn chuyện; Reiko trưởng thành và bóng Reiko 17 tuổi trong mưa','Nói','Cố định','Mưa nhẹ'),
(210,211,'Trung','Reiko chạm khung ảnh Kento','Chạm','Đẩy vào','Mưa nhẹ'),
(212,213,'Trung','Hai chiếc ô bỏ lại trên phố mưa','Mưa','Kéo lùi','Mưa'),
# 28 
(214,216,'Trung','Người dẫn chuyện; tấm gương: Reiko một bên, Makita bên kia','Nói','Cố định','Mưa'),
(217,219,'Trung','Reiko với tổ trọng án; Makita với thuộc hạ — hai đội hình đối xứng','Cúi chào','Cố định','Mưa'),
(220,222,'Trung','Kawakami đứng trong bóng tối sau lưng Makita','Bóng','Đẩy chậm','Tim đập'),
(223,224,'Trung','Chiếc ô đen nằm lại trên phố mưa','Mưa','Kéo lùi','Mưa'),
# 29 
(225,227,'Trung','Người dẫn chuyện; Kikuta đứng ngoài hiên cầm ô chờ','Nói','Cố định','Mưa'),
(228,229,'Trung','Kikuta đứng bên lề khung hình, Reiko ở giữa','Nhìn','Cố định','Mưa'),
(230,231,'Trung','Kikuta và Reiko đi cạnh nhau, Kikuta che ô cho cô','Đi bộ','Kéo lùi','Mưa'),
# 30 
(232,234,'Trung','Người dẫn chuyện; kệ sách cả loạt, cuốn thứ tư sáng lên','Nói','Cố định','Lật sách'),
(235,237,'Trung','Cán cân: giải đố một bên, cảm xúc một bên','Cân','Cố định','Lách cách'),
(238,239,'Trung','Các cuốn sách theo thứ tự: Dâu Đêm, Linh hồn tội lỗi, … Cơn mưa vô hình','Sáng dần','Đẩy chậm','Lật sách'),
# 31 
(240,241,'Toàn','Reiko dưới mái hiên khi mưa tạnh, trời hửng sáng','Mưa tạnh','Kéo lùi','Mưa tạnh, chim'),
(242,243,'Trung','Người dẫn chuyện; câu hỏi: im lặng hay lên tiếng?','Nói','Cố định','Mưa nhẹ'),
(244,245,'Trung','Reiko khép ô, bước ra phố','Đi','Cố định','Chim sáng'),
(246,246,'Trung','Người dẫn chuyện chào tạm biệt; chữ Hẹn gặp lại','Nói','Cố định','Chim sáng'),
]
