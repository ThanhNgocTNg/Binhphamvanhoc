# (câu_đầu, câu_cuối, cỡ cảnh, hình ảnh, chuyển động, máy quay, âm thanh)
# Không tả trực diện cái chết; chỉ gợi bằng đèn dầu, bóng, hàng xóm tụ cửa. Không có tư thế giơ tay thẳng.
SHOTS = [
# 1 
(1,3,'Cận','Bát rau má và củ chuối luộc trên chõng tre, ba mươi đồng bạc gói vải bên cạnh','Khói bay','Đẩy chậm','Gió, gà gáy xa'),
(4,6,'Trung','Lão Hạc cầm gói giấy nhỏ đứng ở cổng nhà Binh Tư, chiều tối','Đưa gói','Cố định','Côn trùng'),
(7,8,'Toàn','Ông giáo nhìn qua hàng rào sang ngôi nhà tranh của lão Hạc','Nhìn','Kéo lùi','Gió'),
# 2 
(9,11,'Trung','Người dẫn chuyện chào; phía sau cánh đồng làng','Nói','Cố định','Gió đồng'),
(12,14,'Toàn','Đồng chiêm trũng, lũy tre, nhãn: làng Đại Hoàng, Hà Nam','Lúa lay','Bay vào','Gió đồng'),
(15,17,'Trung','Người thanh niên gầy xách va li sách trên đường xa','Đi bộ','Kéo lùi','Bước chân'),
(18,19,'Toàn','Cổng làng Vũ Đại, mái đình','Lá rơi','Đẩy chậm','Gió'),
(20,21,'Trung','Người dẫn chuyện cầm sách; nhãn: Lão Hạc · 1943','Nói','Cố định','Lật sách'),
# 3 
(22,23,'Trung','Người dẫn chuyện; nhãn: kể toàn bộ truyện','Nói','Cố định','Gió nhẹ'),
(24,25,'Trung','Người dẫn chuyện; ô bình luận','Nói','Cố định','Gió nhẹ'),
# 4 
(26,27,'Toàn','Ngôi nhà tranh của lão Hạc, mảnh vườn chia ô, buổi sáng','Khói bếp','Bay vào','Chim sẻ'),
(28,29,'Trung','Lão Hạc cuốc đất trong vườn','Cuốc','Cố định','Cuốc đất'),
(30,31,'Trung','Lão Hạc thắp hương trước bàn thờ vợ','Khói hương','Đẩy chậm','Gió'),
(32,33,'Toàn','Cánh đồng khô, người nông dân gánh nặng','Gánh','Cố định','Gió'),
(34,35,'Trung','Nhà ông giáo bên cạnh, ông giáo đọc sách ở hiên','Lật sách','Cố định','Lật sách'),
# 5 
(36,38,'Trung','Người con trai và cô gái đứng hai bên hàng rào','Nhìn nhau','Cố định','Chim'),
(39,41,'Cận','Mâm cau, vò rượu, chồng bạc; nhãn: 100 đồng + cau, rượu','Tiền xếp','Đẩy vào','Đếm tiền'),
(42,44,'Trung','Người con muốn bán vườn; lão Hạc lắc đầu','Nói','Cố định','Gió'),
(45,46,'Trung','Lão Hạc khuyên con, chỉ ra mảnh vườn','Khuyên','Cố định','Gió'),
(47,48,'Toàn','Đám rước dâu nhà phó lý đi qua đầu ngõ','Đi','Kéo lùi','Pháo xa'),
(49,50,'Trung','Người con ngồi lặng trong nhà, lão Hạc đứng nhìn','Ngồi','Đẩy chậm','Gió'),
# 6 
(51,53,'Trung','Người con xách tay nải ra đường làng, ngoảnh lại','Đi','Kéo lùi','Bước chân'),
(54,56,'Trung','Sở mộ phu: bàn giấy, tờ giao kèo, người con điểm chỉ','Ký','Đẩy vào','Đóng dấu'),
(57,59,'Toàn','Rừng cao su xa, hàng phu làm việc','Gió','Cố định','Gió rừng'),
(60,61,'Trung','Lão Hạc khóc ở hiên, con chó vàng nhỏ bên chân','Khóc','Đẩy chậm','Gió'),
(62,63,'Toàn','Lão Hạc đứng một mình ở cổng, năm tháng trôi','Lá rơi','Kéo lùi','Gió'),
# 7 
(64,66,'Trung','Người dẫn chuyện; mảnh vườn nằm gọn trong lòng bàn tay','Nói','Cố định','Gió nhẹ'),
(67,68,'Trung','Người dẫn chuyện; con đường làng dẫn ra xa','Nói','Cố định','Gió nhẹ'),
(69,70,'Trung','Lão Hạc ôm hàng rào vườn nhìn theo con đường','Nhìn','Đẩy chậm','Gió'),
# 8 
(71,73,'Trung','Lão Hạc gọi cậu Vàng, chó chạy tới vẫy đuôi','Chạy','Cố định','Chó sủa vui'),
(74,76,'Trung','Lão Hạc cho cậu Vàng ăn trong bát, gắp thức ăn','Ăn','Đẩy chậm','Bát đũa'),
(77,79,'Trung','Lão Hạc tắm cho cậu Vàng ngoài ao','Té nước','Cố định','Nước ao'),
(80,81,'Trung','Lão Hạc ngồi xoa đầu cậu Vàng dưới gốc cây, nói chuyện','Nói','Đẩy chậm','Gió chiều'),
# 9 
(82,84,'Trung','Người dẫn chuyện; lão Hạc và chó dưới trăng','Nói','Cố định','Gió nhẹ'),
(85,87,'Trung','Người dẫn chuyện; sợi dây nối lão Hạc với bóng người con ở xa','Nói','Cố định','Gió nhẹ'),
# 10 
(88,90,'Toàn','Bão quật vườn chuối, cây gãy','Gió quật','Cố định','Gió bão, mưa'),
(91,93,'Trung','Lão Hạc nằm ốm trên chõng, ho','Ho','Đẩy chậm','Ho, mưa'),
(94,96,'Toàn','Ruộng khô nứt, nồi gạo vơi; nhãn: mất mùa','Gió','Cố định','Gió'),
(97,98,'Trung','Lão Hạc đi xin việc, người ta lắc đầu','Lắc đầu','Cố định','Gió'),
(99,100,'Trung','Lão Hạc nhìn cậu Vàng ăn, tay cầm túi tiền','Nhìn','Đẩy vào','Gió'),
(101,102,'Trung','Lão Hạc kể với ông giáo chuyện bán chó','Nói','Cố định','Gió'),
# 11 
(103,105,'Trung','Lão Hạc sang hiên nhà ông giáo','Đến','Cố định','Bước chân'),
(106,108,'Cận','Lão Hạc cười như mếu, mắt ầng ậng nước','Mếu','Đẩy vào','Im lặng'),
(109,110,'Cận','Mặt lão Hạc co rúm, khóc hu hu','Khóc','Đẩy vào','Gió'),
(111,112,'Trung','Hồi tưởng: cậu Vàng chạy về vẫy đuôi, cúi vào bát','Chạy','Cố định','Chó sủa'),
(113,114,'Trung','Hồi tưởng: hai người đàn ông Mục, Xiên trói chó','Trói','Cố định','Chó ư ử'),
(115,116,'Trung','Ông giáo nghe lão Hạc kể, cúi đầu','Nghe','Cố định','Gió'),
# 12 
(117,119,'Trung','Ông giáo vỗ vai lão Hạc an ủi','Vỗ vai','Cố định','Gió'),
(120,122,'Trung','Lão Hạc cười chua chát','Cười','Đẩy vào','Gió'),
(123,124,'Trung','Ấm chè tươi, đĩa khoai trên chõng; hai người ngồi','Rót nước','Cố định','Rót nước'),
(125,126,'Trung','Lão Hạc đứng dậy xin về','Đứng','Cố định','Gió'),
# 13 
(127,129,'Trung','Người dẫn chuyện; chiếc bát trống của cậu Vàng','Nói','Cố định','Gió nhẹ'),
(130,131,'Trung','Người dẫn chuyện; lão Hạc ngồi một mình bên bát trống','Nói','Cố định','Gió nhẹ'),
(132,133,'Trung','Người dẫn chuyện; túi tiền và mảnh vườn','Nói','Cố định','Gió nhẹ'),
# 14 
(134,136,'Trung','Lão Hạc ngồi nói với ông giáo, chỉ về phía vườn','Nói','Cố định','Gió'),
(137,139,'Cận','Tờ văn tự mảnh vườn, ông giáo cầm bút ghi, tay kia giữ giấy','Viết','Đẩy vào','Bút sột soạt'),
(140,141,'Cận','Hai bàn tay trao gói vải đựng tiền','Trao','Đẩy vào','Đếm tiền'),
(142,143,'Trung','Ông giáo cười, xua tay; lão Hạc khăng khăng','Nói','Cố định','Gió'),
(144,145,'Toàn','Ánh chiều vàng trên hai ngôi nhà','Nắng','Kéo lùi','Gió chiều'),
# 15 
(146,148,'Trung','Người dẫn chuyện; bàn cờ đã xếp xong','Nói','Cố định','Gió nhẹ'),
(149,150,'Trung','Người dẫn chuyện; hai ô: vườn cho con, tiền làm ma','Nói','Cố định','Gió nhẹ'),
(151,152,'Trung','Lão Hạc quét sân sạch sẽ, gọn gàng','Quét','Cố định','Chổi quét'),
# 16 
(153,155,'Trung','Ông giáo mở va li sách gần trống','Mở','Đẩy vào','Lật sách'),
(156,157,'Trung','Ông giáo và lão Hạc ngồi hai đầu chõng, im lặng','Im lặng','Kéo lùi','Gió'),
# 17 
(158,160,'Cận','Bát rau má, củ chuối luộc, sung luộc trên chõng','Khói','Đẩy chậm','Gió'),
(161,162,'Trung','Lão Hạc mò ốc ngoài ao','Mò','Cố định','Nước ao'),
(163,164,'Trung','Lão Hạc gầy rộc, ăn một mình','Ăn','Đẩy vào','Gió'),
(165,166,'Trung','Ông giáo hỏi, lão Hạc cười','Nói','Cố định','Gió'),
(167,168,'Trung','Ông giáo mang bát gạo sang, lão Hạc xua tay từ chối','Từ chối','Cố định','Gió'),
# 18 
(169,171,'Trung','Gian bếp nhà ông giáo, bà giáo nhóm lửa, nói gắt','Nói','Cố định','Lửa tí tách'),
(172,173,'Trung','Ông giáo đứng lặng; đàn con nhỏ ngủ','Đứng','Đẩy chậm','Lửa tí tách'),
(174,175,'Trung','Bà giáo cúi đầu thổi lửa, mệt mỏi','Thổi lửa','Cố định','Lửa'),
# 19 
(176,177,'Trung','Người dẫn chuyện; khuôn mặt bị che nửa bởi lớp sương','Nói','Cố định','Gió nhẹ'),
(178,179,'Trung','Người dẫn chuyện; bàn tay gạt sương đi','Nói','Cố định','Gió nhẹ'),
(180,181,'Trung','Bà giáo và ông giáo nhìn sang nhà lão Hạc, hai ánh nhìn khác nhau','Nhìn','Cố định','Gió'),
# 20 
(182,184,'Trung','Đường làng chiều tối; Binh Tư tựa cổng, cười nhếch mép','Cười','Cố định','Côn trùng đêm'),
(185,187,'Trung','Hồi tưởng: lão Hạc đứng trước Binh Tư, nhận gói giấy','Nhận','Cố định','Côn trùng'),
(188,190,'Trung','Ông giáo đứng chết lặng trên đường làng','Sững','Đẩy vào','Gió'),
# 21 
(191,193,'Trung','Người dẫn chuyện; con đường chia hai nhánh, một nhánh sương mù','Nói','Cố định','Gió nhẹ'),
(194,196,'Trung','Người dẫn chuyện; ông giáo quay lưng bước đi','Nói','Cố định','Gió nhẹ'),
(197,199,'Trung','Người dẫn chuyện; Binh Tư trước tấm gương','Nói','Cố định','Gió nhẹ'),
# 22 
(200,202,'Toàn','Đêm; nhà tranh lão Hạc, ánh đèn dầu chao','Đèn chao','Đẩy chậm','Gió đêm'),
(203,204,'Trung','Ông giáo chạy qua hàng rào','Chạy','Cố định','Bước chân'),
(205,206,'Trung','Hàng xóm tụ ngoài cửa nhà tranh, bóng người trong nhà (không tả thân thể)','Đứng','Cố định','Tim đập'),
(207,208,'Cận','Ngọn đèn dầu tắt trên chõng tre','Tắt','Cố định','Gió'),
# 23 
(209,211,'Toàn','Sáng sớm, sương mù trên mảnh vườn','Sương','Bay vào','Gà gáy'),
(212,214,'Trung','Ông giáo đứng trước nhà lão Hạc, nhớ lại','Đứng','Đẩy chậm','Gió sớm'),
(215,216,'Trung','Binh Tư cúi đầu ở cổng','Cúi đầu','Cố định','Gió'),
(217,218,'Toàn','Mảnh vườn còn nguyên, ông giáo đứng canh','Đứng','Kéo lùi','Gió sớm'),
# 24 
(219,222,'Trung','Người dẫn chuyện; mảnh vườn và ba mươi đồng','Nói','Cố định','Gió nhẹ'),
(223,225,'Trung','Người dẫn chuyện; cán cân: vườn và tiền một bên, bát trống một bên','Nói','Cố định','Gió nhẹ'),
(226,228,'Trung','Người dẫn chuyện; cửa ra duy nhất trong góc tối','Nói','Cố định','Gió nhẹ'),
(229,231,'Trung','Lão Hạc đứng thẳng lưng giữa vườn','Đứng','Đẩy chậm','Gió'),
# 25 
(232,234,'Trung','Người dẫn chuyện; chiếc bát của cậu Vàng','Nói','Cố định','Gió nhẹ'),
(235,237,'Trung','Người dẫn chuyện; bóng lão Hạc và cậu Vàng mờ dần','Nói','Cố định','Gió nhẹ'),
# 26 
(238,241,'Trung','Người dẫn chuyện; người con, bà giáo, Binh Tư đứng quanh nhà tranh','Nói','Cố định','Gió nhẹ'),
(242,244,'Trung','Người dẫn chuyện; xã hội như chiếc cân lệch','Nói','Cố định','Gió nhẹ'),
(245,247,'Trung','Người dẫn chuyện; nhãn: 1943 · trước nạn đói Ất Dậu','Nói','Cố định','Gió nhẹ'),
(248,250,'Toàn','Làng quê đói kém, nồi niêu trống','Gió','Kéo lùi','Gió'),
# 27 
(251,253,'Trung','Người dẫn chuyện; ông giáo ngồi bên đèn dầu viết','Nói','Cố định','Bút sột soạt'),
(254,256,'Trung','Người dẫn chuyện; trang giấy chép chuyện lão Hạc','Nói','Cố định','Bút sột soạt'),
# 28 
(257,259,'Trung','Người dẫn chuyện; mảnh vườn bình minh, nhà tranh trống','Nói','Cố định','Gà gáy'),
(260,261,'Toàn','Ông giáo đứng giữa vườn lúc bình minh','Nắng lên','Kéo lùi','Gió sớm'),
(262,263,'Trung','Người dẫn chuyện chào tạm biệt; chữ Hẹn gặp lại','Nói','Cố định','Gà gáy'),
]
