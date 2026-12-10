# (stt, phan, tieu_de, loi_dan, hinh_anh, sfx)
TITLE = 'Tắt đèn: Ngọn đèn nào đã tắt trong đời chị Dậu? | Tóm tắt & bình phẩm tiểu thuyết của Ngô Tất Tố'
GRADE = dict(mute=0.3, tint=(12, 2, -10), split=((44, 38, 30), (244, 210, 160), 0.42), curve=0.24, vignette=0.18, keep_red=True, red_boost=1.08)  # nâu đất mùa sưu, nắng hanh; đêm đen đặc ở đoạn kết
# Nguồn: tiểu thuyết "Tắt đèn" (Ngô Tất Tố, đăng báo 1937, in sách 1939). Lời kể là của kênh, không trích dài.
SEG = [
(1, 'Mở đầu (hook)', 'Một người mẹ bán con để chuộc chồng',
 'Có một người mẹ dắt đứa con gái bảy tuổi sang nhà một ông nghị giàu có trong làng, để bán nó đi. Đi cùng đứa bé là một ổ chó con mới đẻ, mắt còn chưa mở.\n\n'
 'Người mua mặc cả từng hào. Họ chê con bé gầy, chê con bé ít tuổi, như người ta chê một mớ rau ngoài chợ.\n\n'
 'Người mẹ ấy không độc ác. Chị bán con, vì chồng chị đang bị trói ngoài đình, chỉ vì nhà chị chưa nộp đủ một thứ thuế đánh vào chính cái việc được làm người.\n\n'
 'Chị là chị Dậu, nhân vật chính của Tắt đèn. Hôm nay, chúng ta không chỉ đọc lại đoạn Tức nước vỡ bờ quen thuộc, mà đi hết cuốn sách, để trả lời một câu hỏi: ngọn đèn nào đã tắt trong đời chị Dậu, và ai đã thổi tắt nó?',
 'Chị Dậu dắt cái Tý, tay ôm rổ chó con, đi trên đường làng tới cổng gạch nhà Nghị Quế.', 'Trống xa, gió'),
(2, 'Giới thiệu', 'Ngô Tất Tố, nhà nho viết về người nhà quê',
 'Chào mừng các bạn đến với Bình phẩm văn học. Sau Lão Hạc, hôm nay chúng ta trở lại làng quê Bắc Bộ trước Cách mạng, qua ngòi bút của Ngô Tất Tố.\n\n'
 'Ngô Tất Tố sinh năm 1894 ở làng Lộc Hà, Từ Sơn, Bắc Ninh. Ông là nhà nho, từng đỗ đầu kỳ thi khảo hạch ở xứ Kinh Bắc, nên người ta gọi ông là đầu xứ Tố.\n\n'
 'Nhưng rồi ông bỏ con đường khoa cử để làm báo, viết phóng sự, dịch sách. Ông hiểu người nông dân không phải qua sách vở, mà vì chính ông lớn lên giữa họ.\n\n'
 'Tắt đèn được đăng dần trên báo từ năm 1937, rồi in thành sách năm 1939. Đó là thời mà ở làng quê, mỗi mùa sưu đến là cả làng như có giặc. Sau Cách mạng, Ngô Tất Tố đi kháng chiến, và mất năm 1954 ở chiến khu Việt Bắc.',
 'Người dẫn chuyện; nhà nho già bên án thư; tòa soạn báo; cuốn Tắt đèn.', 'Lật sách'),
(3, 'Trước khi bắt đầu', 'Một lưu ý nhỏ',
 'Video này kể lại toàn bộ cuốn tiểu thuyết, kể cả đoạn kết. Truyện có những cảnh đánh đập và những lần người phụ nữ bị kẻ quyền thế giở trò, mình sẽ kể ở mức vừa đủ để hiểu, không đi vào chi tiết.\n\n'
 'Và phần bình phẩm là góc nhìn của riêng mình. Nếu bạn nghĩ khác, hãy để lại suy nghĩ ở phần bình luận nhé.',
 'Nhãn lưu ý; ô bình luận.', 'Gió nhẹ'),
(4, 'Tóm tắt 1', 'Làng Đông Xá vào mùa sưu',
 'Câu chuyện diễn ra ở làng Đông Xá, vào những ngày thúc sưu. Sưu ở đây là thuế thân, thứ thuế mà mọi người đàn ông từ mười tám tuổi trở lên phải nộp hằng năm, chỉ vì người đó đang sống.\n\n'
 'Không có ruộng cũng phải nộp. Ốm đau cũng phải nộp. Và như chúng ta sẽ thấy, chết rồi cũng chưa chắc đã thoát.\n\n'
 'Ngoài đình, trống thúc sưu đánh suốt ngày đêm. Lý trưởng, chánh tổng ngồi chễm chệ trên sập, trước mặt là sổ sách, roi song và những cuộn thừng. Nhà nào chưa nộp đủ thì người đàn ông bị gọi ra đình, bị trói, bị đánh, cho đến khi người nhà đem tiền đến chuộc.\n\n'
 'Thuế thân là thứ thuế do chính quyền thực dân đặt ra, nhưng người trực tiếp thu lại là bộ máy hương lý trong làng. Làng phải nộp đủ cho cấp trên, nên những kẻ cầm sổ sẵn sàng dùng roi, dùng thừng với chính dân làng mình. Mỗi mùa sưu, họ còn bày cỗ, ăn uống ngay ở đình, trong khi bên ngoài người ta bị trói ngồi chờ người nhà đem tiền đến.\n\n'
 'Tiếng trống ấy vang lên ngay từ những trang đầu, và suốt cuốn sách, nó không bao giờ thật sự dứt.',
 'Đình làng, trống cái, lý trưởng ngồi sập, sổ sách, roi, thừng; dân làng co ro.', 'Trống thúc, gió'),
(5, 'Tóm tắt 2', 'Gia đình chị Dậu',
 'Nhà chị Dậu thuộc hạng cùng đinh, nghèo nhất làng. Xưa kia cũng không đến nỗi, nhưng mẹ anh Dậu mất, rồi chú Hợi, em ruột anh Dậu, cũng mất. Hai đám tang liền nhau, dù tằn tiện đến mấy cũng đã ngốn sạch chút vốn liếng.\n\n'
 'Anh Dậu là người hiền lành, chăm chỉ, nhưng đang ốm nặng, nằm rên trên chõng tre. Hai vợ chồng có ba đứa con: cái Tý bảy tuổi, ngoan ngoãn, biết trông em; thằng Dần còn bé, lúc nào cũng kêu đói; và cái Tỉu còn đang bú.\n\n'
 'Còn chị Dậu là một người đàn bà nhà quê khỏe mạnh, tháo vát, có nhan sắc, và nhất là rất mực thương chồng thương con. Từ bữa khoai bữa cháo đến món nợ ngoài làng, một tay chị lo hết.\n\n'
 'Nhà chỉ còn một túp lều tranh, một ổ chó mới đẻ, mấy gánh khoai. Đến kỳ sưu, nhà chị không còn lấy một đồng. Mà sưu thì không phải một suất, vì trong sổ của làng, nhà chị vẫn còn tên của người đã chết.',
 'Túp lều tranh; anh Dậu ốm trên chõng; chị Dậu bế cái Tỉu, cái Tý trông thằng Dần; ổ chó con.', 'Gió, trẻ khóc'),
(6, 'Tóm tắt 3', 'Anh Dậu bị trói ngoài đình',
 'Vì thiếu sưu, anh Dậu đang ốm cũng bị bọn tay sai lôi ra đình. Chúng trói giật cánh khuỷu anh lại, đánh anh như đánh một con vật, mặc cho anh sốt run cầm cập.\n\n'
 'Chị Dậu chạy vạy khắp làng. Chị gánh khoai đi bán, đi vay khắp xóm, nhưng ai cũng nghèo như nhau. Những nhà có tiền thì hoặc đóng cửa, hoặc đòi lãi cắt cổ.\n\n'
 'Ở nhà, thằng Dần khóc vì đói, cái Tỉu khóc đòi bú. Ngoài đình, tiếng trống vẫn dội từng hồi như giục giã. Càng chạy, chị càng thấy mình bị dồn vào một góc không còn lối ra.\n\n'
 'Chị nhìn quanh túp lều. Không còn gì để bán: không ruộng, không trâu, không đồ đạc đáng giá. Chỉ còn một ổ chó con mới đẻ, và những đứa con của chị.\n\n'
 'Và rồi chị đi đến một quyết định mà không người mẹ nào muốn nghĩ tới.',
 'Anh Dậu bị trói ở đình; chị Dậu gánh khoai đi bán, gõ cửa nhà giàu bị đóng cửa; trẻ khóc trong lều.', 'Trống, trẻ khóc'),
(7, 'Tóm tắt 4', 'Đêm trước khi bán con',
 'Đêm ấy, chị Dậu ngồi bên đứa con gái lớn mà không nói được nên lời. Cái Tý hiểu ra. Con bé khóc, van mẹ đừng bán con, rồi lại hứa sẽ trông em, sẽ ăn ít đi, sẽ làm lụng cho nhà.\n\n'
 'Nhưng rồi chính cái Tý lại nín. Nó thương thầy đang bị trói ngoài đình, thương u phải chạy vạy. Một đứa trẻ bảy tuổi tự nhận lấy phần hy sinh của mình.\n\n'
 'Còn chị Dậu thì ôm con mà khóc. Chị biết rằng sáng mai, chị sẽ tự tay dắt con mình đi.',
 'Đêm, đèn dầu trong lều; chị Dậu ôm cái Tý; thằng Dần ngủ; cái Tỉu trong nôi.', 'Đèn lách tách, khóc khẽ'),
(8, 'Tóm tắt 5', 'Nhà Nghị Quế',
 'Sáng hôm sau, chị Dậu dắt cái Tý sang nhà Nghị Quế, cùng với ổ chó con. Vợ chồng Nghị Quế là một cặp địa chủ vừa giàu vừa keo kiệt. Ông Nghị leo từ chức lý trưởng lên đến nghị viên nhờ cơm rượu, bò lợn biếu quan.\n\n'
 'Bà Nghị soi con bé từ đầu đến chân, chê nó gầy, rồi còn hạ tuổi nó xuống để trả rẻ hơn. Ông Nghị thì chỉ quan tâm đến tờ văn tự. Ông bắt chị điểm chỉ vào giấy, đem về cho chồng ký, rồi xin lý trưởng nhận thực, như thể sợ chị lừa ông.\n\n'
 'Ông giáo dạy học trong nhà ông Nghị được gọi ra viết văn tự. Chị Dậu giơ bàn tay buộc giẻ, chìa hai ngón cho người ta bôi mực, rồi in vào tờ giấy bán đứa con của chính mình. Ông Nghị còn nhân dịp ấy giảng cho chị một bài về sự tử tế của nhà ông, rằng nhà ông mua là thương tình, chứ không ép.\n\n'
 'Ổ chó con cũng được họ mua luôn, rẻ như mua một rổ khoai. Cả đứa con gái lẫn ổ chó, chị Dậu chỉ đổi được vài đồng bạc.\n\n'
 'Lúc đi ra, chị nhặt cái nón rách bị chó nhà ông Nghị cắn, cúi chào vợ chồng ông như người làm công chào chủ. Còn cái Tý thì đứng lại sau lưng chị, trong cái sân gạch ấy.',
 'Sân gạch nhà Nghị Quế; bà Nghị béo soi con bé; ông Nghị cầm văn tự; chị Dậu điểm chỉ; cái Tý đứng lại.', 'Chó sủa, đếm tiền'),
(9, 'Bình phẩm 1', 'Một con người được định giá',
 'Đây là một trong những cảnh nặng nề nhất của văn học Việt Nam. Ngô Tất Tố không cần tả máu, không cần tả nước mắt nhiều. Ông chỉ để vợ chồng Nghị Quế mặc cả, và thế là đủ.\n\n'
 'Trong cái sân gạch ấy, một đứa trẻ có giá ngang một ổ chó con. Và người bán không phải kẻ ác. Kẻ ác là cái trật tự buộc người mẹ phải bán, và cho phép người mua được mặc cả.',
 'Người dẫn chuyện; cán cân: cái Tý một bên, ổ chó một bên, đồng bạc ở giữa.', 'Gió nhẹ'),
(10, 'Tóm tắt 6', 'Thuế của người đã chết',
 'Chị Dậu ôm tiền chạy ra đình, tưởng rằng thế là chồng sẽ được tha. Nhưng lý trưởng lật sổ ra và bảo: tiền này mới đủ suất sưu của anh Dậu. Còn suất sưu của chú Hợi, em ruột anh Dậu, thì vẫn chưa nộp.\n\n'
 'Chú Hợi đã chết từ năm ngoái. Vậy mà sổ sách của làng không biết đến cái chết. Tên người chết chưa được gạch, thì người sống phải nộp thay.\n\n'
 'Đến tận khuya, anh Dậu mới được cởi trói, và người ta khiêng anh về nhà như khiêng một cái xác. Anh nằm sóng soài trên chõng, không còn biết gì nữa.\n\n'
 'Chị Dậu ngồi bên chồng suốt đêm. Chị đã bán đứa con gái lớn, mà chồng chị vẫn bị đánh đến thế này. Tiền đã nộp, con đã bán, mà món nợ vẫn chưa hết. Chị không biết ngày mai sẽ lấy gì để nộp tiếp, chỉ biết rằng tiếng trống ngoài đình vẫn chưa dứt.',
 'Đình đêm; lý trưởng lật sổ, ngón tay chỉ tên chú Hợi; chị Dậu sững sờ; hai người khiêng anh Dậu về trên cáng tre.', 'Trống, gió đêm'),
(11, 'Bình phẩm 2', 'Cái máy thu thuế',
 'Chi tiết thuế của người chết là chỗ Ngô Tất Tố cay đắng nhất. Ông cho thấy cái máy thu thuế ở làng quê ngày ấy không nhìn con người, nó chỉ nhìn sổ sách.\n\n'
 'Trong sổ có tên, thì phải có tiền. Người sống hay người chết, ốm hay khỏe, có con phải bán hay không, chẳng có dòng nào trong sổ ghi những điều ấy.\n\n'
 'Và những người cầm sổ cũng không hẳn là ác quỷ. Lý trưởng cũng phải nộp đủ cho trên, nếu thiếu thì chính hắn bị phạt. Cái đáng sợ là ở chỗ ấy: ai cũng chỉ làm đúng phần việc của mình, và cộng lại thành một bộ máy nghiền nát con người.',
 'Người dẫn chuyện; cuốn sổ sưu khổng lồ, tên người chết chưa gạch.', 'Lật sổ'),
(12, 'Tóm tắt 7', 'Bát cháo hàng xóm',
 'Sáng hôm sau, bà lão hàng xóm thương tình, mang sang cho một bát gạo. Chị Dậu nấu một nồi cháo loãng, múc ra bát, quạt cho chóng nguội, rồi nâng chồng dậy, mời anh ăn lấy vài húp cho lại sức.\n\n'
 'Anh Dậu run rẩy kề bát cháo vào miệng. Đúng lúc ấy, ngoài ngõ vang lên tiếng quát tháo.\n\n'
 'Cai lệ và người nhà lý trưởng sầm sập kéo vào, roi song, tay thước, dây thừng, để bắt anh Dậu ra đình lần nữa, vì suất sưu của người em đã chết. Anh Dậu vừa run run ngồi dậy, nghe tiếng quát thì lăn đùng ra chõng, bát cháo chưa kịp húp.',
 'Bà lão hàng xóm mang bát gạo; chị Dậu quạt cháo; anh Dậu kề bát cháo; cai lệ và người nhà lý trưởng xông vào ngõ.', 'Quạt, quát tháo'),
(13, 'Tóm tắt 8', 'Tức nước vỡ bờ',
 'Chị Dậu van xin. Chị gọi hắn là ông, xưng là cháu, xin khất cho đến khi chồng đỡ ốm. Đáp lại, tên cai lệ bịch luôn vào ngực chị mấy bịch, rồi sấn đến định trói anh Dậu.\n\n'
 'Lúc ấy, người đàn bà hiền lành ấy không nhịn được nữa. Chị liều mạng cự lại, đổi giọng gọi hắn là ông, xưng là tôi, bảo chồng tôi đau ốm, ông không được phép hành hạ.\n\n'
 'Tên cai lệ vẫn tát vào mặt chị, nhảy vào cạnh anh Dậu. Chị nghiến hai hàm răng, gọi hắn là mày, xưng là bà. Chị túm cổ hắn, ấn dúi ra cửa, và hắn ngã chỏng quèo trên mặt đất.\n\n'
 'Người nhà lý trưởng xông vào, bị chị túm tóc lẳng cho một cái, ngã nhào ra thềm. Anh Dậu hoảng hốt can vợ, rằng đánh người nhà nước là phải tù. Chị trả lời rằng thà ngồi tù, chứ để chúng nó làm tình làm tội mãi thế thì chị không chịu được.',
 'Chị Dậu chắp tay van xin; cai lệ đánh chị; chị Dậu đứng thẳng, túm cổ cai lệ ấn ra cửa; người nhà lý trưởng ngã nhào.', 'Quát, ngã đánh huỵch'),
(14, 'Bình phẩm 3', 'Ba lần đổi cách xưng hô',
 'Đoạn này hay nhất là ở cách xưng hô. Từ cháu với ông, sang tôi với ông, rồi bà với mày. Chỉ trong mấy câu thoại, một người đàn bà cúi đầu đã đứng thẳng lên.\n\n'
 'Nhưng hãy để ý: chị không vùng lên vì một lý tưởng nào. Chị vùng lên vì một bát cháo chưa kịp húp, vì người chồng vừa ngất. Đó là sức mạnh của tình thương bị dồn đến chân tường. Ông bà ta gọi đúng tên nó: tức nước thì vỡ bờ.',
 'Người dẫn chuyện; ba bậc thang: cháu với ông, tôi với ông, bà với mày.', 'Gió nhẹ'),
(15, 'Tóm tắt 9', 'Lên huyện',
 'Sau trận ấy, chị Dậu bị giải lên huyện. Chị bị trói hai tay, nhịn đói đi bộ cả quãng đường dài, mà trong đầu vẫn chỉ nghĩ đến chồng, đến cái Tý, thằng Dần, cái Tỉu.\n\n'
 'Ở huyện, quan tri phủ Tư Ân là một kẻ nổi tiếng háo sắc. Thấy chị có nhan sắc, hắn giở trò, định lấy việc tha tội để đổi lấy thân xác chị.\n\n'
 'Chị Dậu cự tuyệt, vùng ra khỏi tay quan. Một người đàn bà nhà quê, tay vừa bị trói, đứng giữa huyện đường, dám chống lại cả một ông quan. Cái gan ấy cũng chính là cái gan đã quật ngã tên cai lệ. Người đàn bà nghèo ấy có thể bán con, bán chó, bán sức lao động, nhưng nhất định không bán mình.\n\n'
 'Chị được thả về. Nhưng món nợ sưu thì vẫn còn đó, và trong nhà vẫn không có lấy một hạt gạo.',
 'Đường lên huyện, chị Dậu bị trói tay đi giữa lính; công đường huyện; quan phủ ngồi sập; chị Dậu vùng ra.', 'Bước chân, gió'),
(16, 'Bình phẩm 4', 'Cái quyền lực ăn thịt người',
 'Từ đình làng lên đến huyện đường, Ngô Tất Tố vẽ ra một chiếc thang quyền lực. Ở bậc thấp nhất là cai lệ, ở bậc cao hơn là lý trưởng, chánh tổng, rồi đến quan phủ.\n\n'
 'Bậc nào cũng ăn vào người nông dân một miếng. Ở dưới thì ăn tiền, ăn gạo. Ở trên thì ăn cả nhân phẩm của người đàn bà. Và chị Dậu, người đứng dưới cùng, phải đỡ cả chiếc thang ấy trên vai.',
 'Người dẫn chuyện; chiếc thang: cai lệ, lý trưởng, chánh tổng, quan phủ; chị Dậu dưới chân thang.', 'Gió nhẹ'),
(17, 'Tóm tắt 10', 'Đi ở vú',
 'Để có tiền trả nợ và nuôi chồng con, chị Dậu nhận lời lên tỉnh đi ở vú cho nhà một quan cụ. Chị phải để đứa con nhỏ đang bú ở nhà, để mang sữa của mình đi nuôi con nhà giàu.\n\n'
 'Hãy hình dung hình ảnh ấy: một người mẹ có sữa, nhưng sữa ấy không thuộc về con mình. Sữa ấy cũng là một thứ hàng, được mua bằng tiền, giống như cái Tý, giống như ổ chó con.\n\n'
 'Lúc ra đi, chị ngoảnh lại túp lều, nơi chồng còn ốm, thằng Dần còn đói, cái Tỉu còn khóc đòi mẹ. Ở nhà quan cụ, chị làm lụng, cho đứa bé nhà giàu bú, được ăn no hơn ở nhà. Nhưng đêm nào chị cũng nghĩ đến cái Tỉu đang khóc vì đói sữa, nghĩ đến chồng còn ốm, đến thằng Dần, và đến cái Tý ở nhà Nghị Quế.\n\n'
 'Chị nghĩ rằng ít ra ở đó chị được yên thân. Nhưng chị đã nhầm.',
 'Chị Dậu bế cái Tỉu trao lại cho chồng; ngoảnh lại túp lều; cổng dinh thự nhà quan cụ trên tỉnh.', 'Trẻ khóc, gió'),
(18, 'Tóm tắt 11', 'Đêm tắt đèn',
 'Ông chủ nhà là một cụ cố đã ngoài tám mươi tuổi, râu tóc bạc phơ, ngoài mặt thì đạo mạo, được cả nhà kính sợ.\n\n'
 'Một đêm, khi cả nhà đã tắt đèn đi ngủ, lão già ấy mò vào buồng chị Dậu. Chị vùng dậy, giằng ra, xô cửa chạy thẳng ra ngoài.\n\n'
 'Ngoài kia, trời tối đen như mực, như cái tiền đồ của chị. Câu văn ấy là câu kết của cuốn tiểu thuyết, và cũng là lời giải cho cái tên Tắt đèn. Đêm hôm ấy, cả nhà quan đã tắt đèn đi ngủ, và trong bóng tối ấy, kẻ quyền thế lộ ra bộ mặt thật. Không có cảnh đoàn tụ, không có lời giải thoát. Chỉ có một người đàn bà chạy vào bóng đêm.',
 'Dinh thự đêm, đèn tắt từng ngọn; bóng ông lão ở cửa buồng; chị Dậu chạy ra cổng vào màn đêm đen đặc.', 'Gió đêm, cửa xô'),
(19, 'Bình phẩm 5', 'Ngọn đèn nào đã tắt?',
 'Giờ quay lại câu hỏi ở đầu video. Ngọn đèn nào đã tắt trong đời chị Dậu?\n\n'
 'Có lẽ không phải một ngọn, mà nhiều ngọn, tắt dần qua từng chương. Ngọn đèn của gia đình tắt khi cái Tý bị bán đi. Ngọn đèn của công lý tắt khi người chết vẫn phải nộp thuế. Ngọn đèn của chút bình yên cuối cùng tắt trong căn buồng nhà cụ cố.\n\n'
 'Nhưng có một ngọn chưa bao giờ tắt: đó là phẩm giá của chị. Chị bán con, bán chó, bán sữa, nhưng không bao giờ bán mình. Chị chạy vào bóng tối, nhưng là chạy để giữ lấy chính mình.',
 'Người dẫn chuyện; những ngọn đèn dầu tắt dần; một đốm lửa nhỏ còn cháy trong tay chị Dậu.', 'Gió nhẹ'),
(20, 'Bình phẩm 6', 'Những đứa trẻ',
 'Có một nhóm nhân vật ít được nhắc đến khi nói về Tắt đèn: những đứa trẻ. Cái Tý bảy tuổi bị bán đi làm con ở. Thằng Dần lúc nào cũng đói. Cái Tỉu còn đỏ hỏn mà đã phải xa sữa mẹ.\n\n'
 'Chúng không làm gì sai, không nợ ai đồng nào, vậy mà mùa sưu nào chúng cũng là những người trả giá đầu tiên. Cái Tý trả bằng tuổi thơ, cái Tỉu trả bằng dòng sữa của mẹ.\n\n'
 'Ngô Tất Tố không viết nhiều về chúng, nhưng chỉ cần vài nét: một đứa trẻ tự nín khóc để mẹ đỡ khổ, một đứa bé bị bỏ lại khi mẹ đi ở vú. Ông khiến người đọc hiểu rằng nghèo đói không chỉ lấy đi miếng ăn, mà còn lấy đi cả tương lai của một thế hệ.',
 'Người dẫn chuyện; cái Tý trong sân nhà Nghị Quế, thằng Dần cầm củ khoai, cái Tỉu trong nôi.', 'Gió nhẹ'),
(21, 'Bình phẩm 7', 'Ai đã thổi tắt?',
 'Còn ai đã thổi tắt những ngọn đèn ấy? Không phải chỉ một người. Là cai lệ, là lý trưởng, là vợ chồng Nghị Quế, là quan phủ, là cụ cố. Mỗi người một hơi, và chẳng ai thấy mình có lỗi.\n\n'
 'Ngô Tất Tố không tô hồng, không gán cho ai một cái kết công bằng. Ông để cuốn sách tắt đèn đúng lúc tối nhất, như một lời tố cáo: chừng nào cái trật tự ấy còn, thì đêm ấy vẫn còn.',
 'Người dẫn chuyện; năm bóng người quanh ngọn đèn, mỗi người thổi một hơi.', 'Gió thổi'),
(22, 'Bình phẩm 8', 'Chị Dậu, người đàn bà của làng quê',
 'Chị Dậu là một trong những nhân vật nữ đẹp nhất của văn học hiện thực. Đẹp không chỉ ở nhan sắc, mà ở chỗ chị chịu đựng nhiều đến thế mà không bao giờ hèn đi.\n\n'
 'Chị nhẫn nhịn khi còn nhịn được, van xin khi còn van xin được, bán đi tất cả những gì có thể bán. Nhưng có một giới hạn chị không bao giờ bước qua: thân thể và phẩm giá của mình. Mỗi lần kẻ quyền thế chạm vào giới hạn ấy, dù là cai lệ, quan phủ hay cụ cố, người đàn bà hiền lành ấy đều vùng lên.\n\n'
 'Có người nói chị Dậu là hình ảnh của người nông dân Việt Nam trước Cách mạng: hiền lành, chịu thương chịu khó, nhưng khi bị dồn đến đường cùng thì sức phản kháng là không thể đo được.',
 'Người dẫn chuyện; chị Dậu đứng giữa sân, lưng thẳng, tay ôm con.', 'Gió nhẹ'),
(23, 'Bình phẩm 9', 'Vợ chồng Nghị Quế và tiếng cười cay đắng',
 'Bên cạnh nỗi khổ của chị Dậu, Ngô Tất Tố cũng biết cười. Vợ chồng Nghị Quế là những nhân vật trào phúng sắc nét: giàu mà keo, học ít mà thích giảng đạo lý, mua một đứa trẻ mà làm như đang làm phúc.\n\n'
 'Nhưng tiếng cười ấy cay đắng. Vì ta biết rằng chính những người như ông bà Nghị mới là người ngồi trên chiếu trên ở làng, là người được quan trên tin cậy, còn chị Dậu thì phải cúi chào họ mà đi ra.\n\n'
 'Và cuốn sách ra đời đúng lúc báo chí được nói thẳng hơn, vào những năm cuối thập niên ba mươi. Nhờ thế, những trang viết về sưu thuế, về cường hào mới có thể đến được tay người đọc.',
 'Người dẫn chuyện; ông bà Nghị ngồi sập gụ, chị Dậu cúi chào dưới thềm.', 'Gió nhẹ'),
(24, 'Bình phẩm 10', 'Nghệ thuật của Tắt đèn',
 'Về nghệ thuật, Ngô Tất Tố viết như một nhà báo đi điều tra. Ông biết chính xác giá một suất sưu, cách người ta làm văn tự bán con, cách một phiên thúc sưu diễn ra ngoài đình. Những chi tiết ấy khiến cuốn sách giống một phóng sự hơn là một câu chuyện bịa.\n\n'
 'Nhưng ông cũng là nhà văn. Ông biết dừng lại đúng chỗ, biết để một hình ảnh nói thay cho cả trang giải thích: một bát cháo chưa kịp húp, một cái nón rách bị chó cắn, một câu văn kết tối như mực.',
 'Người dẫn chuyện; bàn viết có sổ ghi chép; bát cháo, cái nón rách, ngọn đèn.', 'Bút sột soạt'),
(25, 'Kết', 'Hẹn gặp lại',
 'Tắt đèn là câu chuyện của một mùa sưu, nhưng cũng là câu chuyện của mọi người phụ nữ phải gồng mình đỡ cả gia đình trước những thứ to lớn hơn mình.\n\n'
 'Gần một trăm năm đã trôi qua, thuế thân không còn, đình làng không còn tiếng trống thúc sưu. Nhưng những câu hỏi mà Tắt đèn đặt ra vẫn còn đó: một con người đáng giá bao nhiêu, và ai có quyền định giá họ.\n\n'
 'Lần tới, khi nghe ai đó nói về sự cam chịu của người nông dân ngày xưa, hãy nhớ đến chị Dậu, người đã cam chịu đến tận cùng, rồi đứng thẳng lên khi không thể cam chịu được nữa.\n\n'
 'Cảm ơn các bạn đã đồng hành cùng Bình phẩm văn học. Nếu thấy video có ích, hãy bấm thích, đăng ký kênh và để lại suy nghĩ của bạn về chị Dậu ở phần bình luận. Hẹn gặp lại các bạn trong tập sau.',
 'Người dẫn chuyện; chị Dậu đứng ở bờ ruộng lúc bình minh; chữ Hẹn gặp lại.', 'Gà gáy, gió sớm'),
]
