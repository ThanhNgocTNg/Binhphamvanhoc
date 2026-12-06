# (câu_đầu, câu_cuối, cỡ cảnh, hình ảnh, chuyển động, máy quay, âm thanh)
SHOTS = [
# 1 Hook
(1,1,"Toàn","Con đường làng chiều tà, Chí Phèo cầm chai rượu đi lảo đảo","Chí lắc lư, miệng mở","Lia theo","Chó sủa xa"),
(2,2,"Trung","Chí ngửa mặt chửi trời, tay vung chai","Miệng mấp máy, tay vung","Đẩy chậm","Không"),
(3,4,"Toàn","Dãy nhà hai bên đóng cửa, chỉ ló ra vài con mắt","Mắt chớp sau khe cửa","Kéo lùi","Không"),
(5,5,"Trung","Bóng Chí cầm dao trước cổng nhà Bá Kiến","Bóng dao lóe","Đẩy chậm","Không"),
(6,6,"Chèn chữ","\"Ai cho tao lương thiện?\" trên nền đỏ – đen","Chữ rung nhẹ","Cố định","Tim đập một nhịp"),
(7,8,"Cận","Chân dung lập thể Chí Phèo nửa sáng nửa tối","Chớp mắt","Đẩy chậm","Không"),
(9,9,"Toàn","Ba vật thể: Bá Kiến, bát cháo hành, cổng làng Vũ Đại","Từng vật sáng lên","Cố định","Không"),
(10,10,"Toàn","Cổng làng Vũ Đại, tựa đề CHÍ PHÈO","Tre đung đưa","Bay vào","Chuông chùa"),
# 2 Tác giả
(11,12,"Toàn","Cuốn sách mở, cậu Vàng nhỏ trên trang (gợi tập Lão Hạc)","Đuôi vẫy","Cố định","Không"),
(13,14,"Trung","Ba bìa sách: Cái lò gạch cũ / Đôi lứa xứng đôi / Chí Phèo","Bìa lật lần lượt","Cố định","Lật sách"),
(15,16,"Trung","Trang lời tựa cũ năm 1941, bìa Luống cày","Trang lật","Đẩy chậm","Lật sách"),
(17,21,"Toàn","Ba khung: lò gạch / đôi trai gái / chân dung Chí","Mỗi khung sáng khi được nhắc","Cố định","Không"),
# 3 Lò gạch
(22,22,"Toàn","Lò gạch bỏ hoang trong sương; người thả ống lươn cúi nhìn","Người đàn ông cúi xuống","Đẩy chậm","Gió sớm"),
(23,25,"Trung","Bà góa mù bế đứa bé; bóng bác phó cối mờ","Bóng mờ dần","Cố định","Không"),
(26,26,"Toàn","Cậu bé đi ở, quét sân nhà người","Chổi đưa","Lia ngang","Không"),
(27,28,"Cận","Cậu bé đứng một mình giữa sân trống","Chớp mắt","Kéo lùi","Không"),
(29,30,"Trung","Chí trai trẻ hiền lành cày ruộng cho nhà Bá Kiến","Thở, gật gù","Cố định","Không"),
(31,31,"Trung","Giấc mơ: mái nhà nhỏ, khung cửi, con lợn","Khói bếp","Đẩy chậm","Không"),
# 4 Đi tù
(32,34,"Trung","Bà Ba gọi vọng từ cửa buồng; Chí cúi đầu","Bà Ba vẫy tay","Cố định","Không"),
(35,35,"Cận","Bá Kiến nheo mắt ghen","Mắt nheo","Đẩy nhanh","Không"),
(36,38,"Toàn","Hai lính lệ giải Chí đi trên đường đê","Bước đi","Lia theo","Tiếng xích"),
(39,40,"Toàn","Song sắt nhà tù, chữ 7–8 năm","Bóng song sắt","Kéo lùi","Không"),
# 5 Quỷ dữ
(41,42,"Cận","Chí sau tù: đầu trọc, mặt sẹo, ngực xăm rồng phượng","Chớp mắt, thở","Đẩy chậm","Không"),
(43,43,"Trung","Chí ngồi chợ với chai rượu, đĩa thịt chó","Lắc lư","Cố định","Tiếng chợ"),
(44,45,"Trung","Bá Kiến trên sập gụ đưa chén rượu cho Chí","Bá Kiến cười","Cố định","Không"),
(46,47,"Toàn","Chí cầm dao, sau lưng là nhà cửa đổ vỡ","Dao lóe","Lia ngang","Không"),
(48,48,"Toàn","Dân làng chỉ trỏ, bóng Chí như quỷ đỏ","Dân làng lùi lại","Kéo lùi","Xì xào"),
# 6 Cơn say
(49,50,"Trung","Chí nằm ngủ gục bên chai rượu, trăng – mặt trời luân phiên","Thở","Cố định","Không"),
(51,53,"Cận","Mặt Chí đờ đẫn, mắt lờ đờ","Chớp chậm","Đẩy chậm","Không"),
(54,54,"Toàn","Dân làng nhìn Chí như nhìn con vật","Ngón tay chỉ","Cố định","Không"),
# 7 Bình: tiếng chửi
(55,57,"Toàn","Chí đứng giữa ngã ba chửi, nhà quanh đóng cửa","Miệng mở","Kéo lùi","Chó sủa xa"),
(58,60,"Trung","Chí và những ô cửa đóng; từ miệng hắn là sóng âm vọng ra","Sóng âm loang","Cố định","Không"),
(61,62,"Toàn","Làng im lặng dưới trăng","Tre đung đưa","Lia ngang","Không"),
(63,64,"Cận","Chí một mình, xung quanh là khoảng trống tối","Thở","Kéo lùi","Không"),
# 8 Lần đầu đến nhà Bá Kiến
(65,66,"Toàn","Cổng nhà Bá Kiến, Chí xách vỏ chai chửi","Tay vung chai","Cố định","Không"),
(67,68,"Toàn","Chí nằm lăn giữa sân, mặt rạch; đám đông vây","Đám đông chỉ trỏ","Kéo lùi","Đám đông xôn xao"),
(69,70,"Trung","Bá Kiến bước ra thềm, xua tay đuổi đám đông","Tay xua","Đẩy chậm","Không"),
(71,72,"Trung","Bá Kiến mời Chí uống rượu trong nhà; đồng bạc trên chiếu","Bá Kiến cười","Cố định","Tiếng đồng bạc"),
(73,75,"Trung","Bá Kiến chỉ tay về phía nhà Đội Tảo; Chí cầm dao","Tay chỉ","Cố định","Không"),
# 9 Bình: đẩy và kéo
(76,77,"Chèn chữ","Ba câu: mềm nắn rắn buông / đầu bò trị đầu bò / đẩy xuống sông rồi dắt lên","Chữ hiện lần lượt","Cố định","Không"),
(78,80,"Toàn","Bàn tay lớn: một tay đẩy, một tay kéo con rối mặt Chí","Con rối lắc","Cố định","Không"),
(81,83,"Trung","Cánh cửa nhà tù mở ra, Chí bước ra thành bóng quỷ","Bóng loang","Đẩy chậm","Tiếng cửa sắt"),
(84,85,"Toàn","Làng Vũ Đại êm ả nhìn từ trên cao","Khói bếp, mây","Bay ngang","Không"),
# 10 Bình: Bá Kiến sợ ai
(86,88,"Trung","Bá Kiến ngồi sập gụ, tay cầm dây xích","Bá Kiến gật gù","Đẩy chậm","Không"),
(89,92,"Trung","Chí như con chó dữ bị xích sau lưng Bá Kiến","Chí gầm gừ","Cố định","Tiếng xích"),
(93,94,"Cận","Bá Kiến mỉm cười điềm tĩnh","Cười","Đẩy chậm","Không"),
(95,96,"Đặc tả","Con dao quay mũi về phía Bá Kiến","Dao xoay","Cố định","Không"),
# 11 Đêm trăng
(97,97,"Toàn","Vườn chuối dưới trăng, Chí say đi tới","Lá chuối đung đưa","Lia theo","Côn trùng đêm"),
(98,99,"Trung","Thị Nở ngủ quên bên đôi thùng nước dưới gốc chuối","Thở","Đẩy chậm","Nước sông"),
(100,100,"Toàn","Hai bóng người nhỏ bé giữa vườn chuối, trăng lớn","Lá đung đưa","Kéo lùi","Côn trùng đêm"),
# 12 Bát cháo
(101,102,"Trung","Thị Nở dìu Chí vào lều","Chí ôm bụng","Cố định","Không"),
(103,104,"Trung","Lều sáng sớm, nắng xiên qua vách, Chí tỉnh dậy","Chớp mắt","Đẩy chậm","Gà gáy"),
(105,107,"Toàn","Ngoài lều: chim bay, người đi chợ, thuyền chài","Chim bay","Lia ngang","Chim hót, tiếng chợ"),
(108,109,"Trung","Thị Nở bưng bát cháo hành bốc khói vào","Khói bốc","Cố định","Không"),
(110,111,"Cận","Chí cầm bát cháo, mắt ướt","Nước mắt","Đẩy chậm","Không"),
# 13 Tuổi già
(112,113,"Trung","Chí ngồi trên chõng nhìn ra cửa; giấc mơ gia đình mờ trên vách","Thở","Cố định","Không"),
(114,115,"Toàn","Con dốc, Chí đứng ở đỉnh nhìn xuống phía bên kia tối","Gió","Kéo lùi","Gió"),
(116,117,"Cận","Mặt Chí lo sợ","Chớp mắt","Đẩy nhanh","Tim đập"),
(118,118,"Trung","Chí đứng dậy, chìa tay ra cửa","Tay chìa","Cố định","Không"),
# 14 Bình: bát cháo đầu tiên
(119,121,"Toàn","Chim trên cành, chợ họp, Chí ngồi trong lều như sau tấm kính","Chim bay","Lia ngang","Chim hót"),
(122,123,"Trung","Ánh sáng chiếu vào lều, chiếu lên Chí","Ánh sáng loang","Đẩy chậm","Không"),
(124,126,"Đặc tả","Bát cháo hành, hơi khói thành hình mái nhà","Khói bốc","Đẩy chậm","Không"),
(127,129,"Trung","Bàn tay thị Nở chìa ra; cánh cửa hé mở","Cửa hé","Cố định","Không"),
# 15 Năm ngày
(130,132,"Trung","Chí và thị Nở ngồi bên hiên, cười","Cười, gật gù","Cố định","Không"),
(133,134,"Toàn","Năm khung nhỏ: năm ngày bên nhau","Các khung sáng lần lượt","Cố định","Không"),
(135,137,"Trung","Bà cô thị Nở chống gậy, giận dữ","Bà cô chỉ tay","Đẩy nhanh","Không"),
(138,138,"Cận","Bà cô mắng xối xả","Miệng mở","Cố định","Không"),
(139,139,"Trung","Thị Nở chửi vào mặt Chí rồi quay đi","Thị Nở chỉ tay","Cố định","Không"),
# 16 Bình: thị Nở
(140,142,"Cận","Thị Nở chân dung lập thể","Chớp mắt","Đẩy chậm","Không"),
(143,145,"Trung","Thị Nở đắp chiếu cho Chí ốm","Thị Nở cúi xuống","Cố định","Không"),
(146,148,"Trung","Thị Nở giữa ngã ba: lều Chí sáng ấm, bóng bà cô và làng đen kịt","Thị Nở quay đầu","Cố định","Không"),
(149,151,"Toàn","Thị Nở nhỏ bé trước đám đông làng","Đám đông chỉ trỏ","Kéo lùi","Xì xào"),
# 17 Ai cho tao lương thiện
(152,153,"Trung","Chí níu tay thị Nở, thị đẩy ra","Tay đẩy","Cố định","Không"),
(154,156,"Cận","Chí uống rượu, mùi cháo hành như làn khói quanh hắn","Khói lượn","Đẩy chậm","Không"),
(157,158,"Toàn","Chí xách dao đi trên đường làng, rẽ về phía nhà Bá Kiến","Bước đi","Lia theo","Bước chân"),
(159,161,"Trung","Chí đứng giữa sân nhà Bá Kiến, Bá Kiến trên sập","Chí hét","Đẩy nhanh","Không"),
(162,162,"Cận","Chí sờ những vết sẹo trên mặt","Tay sờ mặt","Đẩy chậm","Không"),
(163,163,"Toàn","Bố cục lập thể vỡ vụn đỏ – đen, con dao, không vẽ trực diện máu","Các mảng rung","Rung máy","Tim đập dồn rồi im"),
# 18 Bình: đòi lương thiện
(164,165,"Toàn","Con đường chia hai ngả: nhà thị Nở / nhà Bá Kiến; dấu chân Chí rẽ về Bá Kiến","Dấu chân hiện dần","Cố định","Không"),
(166,167,"Cận","Chí nhìn thẳng, mắt tỉnh táo","Chớp mắt","Đẩy chậm","Không"),
(168,170,"Trung","Bá Kiến với rương tiền, nhưng tay trắng trước chữ \"lương thiện\"","Rương mở","Cố định","Tiếng đồng bạc"),
(171,174,"Chèn chữ","\"Ai cho tao lương thiện?\" lơ lửng trên nền tối, các mảnh mặt Chí","Mảnh ghép xoay","Cố định","Không"),
# 19 Lò gạch
(175,176,"Toàn","Dân làng tụm năm tụm ba bàn tán","Xì xào","Lia ngang","Xì xào"),
(177,177,"Trung","Lý Cường ngồi thay chỗ Bá Kiến trên sập","Gật gù","Cố định","Không"),
(178,180,"Trung","Thị Nở đứng ở cửa lều, tay đặt lên bụng","Thở","Đẩy chậm","Không"),
(181,181,"Toàn","Lò gạch cũ trong sương, giống cảnh mở đầu","Sương trôi","Kéo lùi","Gió sớm"),
# 20 Bình: vòng lặp
(182,183,"Toàn","Vòng tròn: lò gạch → đứa bé → nhà tù → chén rượu → con dao → lò gạch","Vòng xoay","Cố định","Không"),
(184,185,"Trung","Đứa bé trong lò gạch; sập gụ nhà Bá Kiến vẫn còn","Bé cựa","Cố định","Không"),
(186,188,"Toàn","Bánh răng cỗ máy lập thể nghiến những hình người nhỏ","Bánh răng quay","Cố định","Tiếng máy"),
(189,190,"Toàn","Làng Vũ Đại, một ngọn đèn nhỏ thắp lên","Đèn lập lòe","Đẩy chậm","Không"),
# 21 Hai số phận
(191,192,"Toàn","Chia đôi: lão Hạc bên mảnh vườn / Chí Phèo bên chai rượu, cổng làng ở giữa","Hai người thở","Cố định","Không"),
(193,195,"Trung","Lão Hạc ôm gói tiền; Chí Phèo ôm mặt","Chớp mắt","Cố định","Không"),
(196,199,"Toàn","Cậu Vàng và đĩa thịt chó ở hai đầu cán cân","Cán cân chao","Cố định","Không"),
(200,204,"Toàn","Hai con đường: lão Hạc rẽ một ngả, Chí đứng ở ngã ba bị chắn","Lão bước, Chí đứng","Kéo lùi","Không"),
# 22 Ai đã giết
(205,207,"Chèn chữ","\"Ai đã giết Chí Phèo?\" trên nền đỏ","Chữ rung","Cố định","Không"),
(208,211,"Toàn","Vòng tròn nhân vật quanh Chí: Bá Kiến, lính lệ, bà cô, dân làng","Mỗi người quay đi","Cố định","Không"),
(212,214,"Trung","Những cái nhãn \"quỷ dữ\" dán lên Chí","Nhãn bay tới","Đẩy chậm","Không"),
(215,217,"Đặc tả","Một bát cháo hành bên cạnh một chỗ trống cho bát thứ hai","Khói bốc","Đẩy chậm","Không"),
# 23 Kết
(218,221,"Trung","Chí trẻ hiền lành bên ruộng, đối diện Chí sau tù","Hai người nhìn nhau","Cố định","Không"),
(222,223,"Toàn","Làng quê hôm nay, ngọn tre, mặt trời","Tre đung đưa","Lia ngang","Gió nhẹ"),
(224,228,"Chèn chữ","Nút đăng ký + câu hỏi bình luận; tập sau: Đời thừa","Nút nhấp nháy","Cố định","Không"),
(229,229,"Toàn","Bát cháo hành trên chõng trong lều trống, nắng sớm, xa xa lò gạch","Khói bốc","Kéo lùi, tối dần","Chuông khép lại"),
]
