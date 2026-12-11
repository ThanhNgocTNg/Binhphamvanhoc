# (stt, phan, tieu_de, loi_dan, hinh_anh, sfx)
TITLE = 'Mắt biếc: Vì sao Ngạn bỏ đi đúng lúc được yêu? | Tóm tắt & bình phẩm tiểu thuyết của Nguyễn Nhật Ánh'
GRADE = dict(mute=0.20, tint=(6, 2, 4), split=((40, 36, 58), (248, 226, 190), 0.38), curve=0.18, vignette=0.16, keep_red=True, red_boost=1.0)  # hoài niệm: tím hoa sim trong bóng, nắng vàng ấm; thành phố xám lạnh hơn
# Nguồn: tiểu thuyết "Mắt biếc" (Nguyễn Nhật Ánh, in lần đầu 1990). Tác phẩm còn bản quyền: kể bằng lời của kênh, không chép thơ, lời bài hát hay đoạn văn.
# Mỗi tập đứng độc lập: không nhắc tới tác phẩm/tập khác của kênh.
SEG = [
(1, 'Mở đầu (hook)', 'Người đàn ông bỏ đi đúng lúc được yêu',
 'Có một người đàn ông yêu một cô gái suốt gần hai mươi năm. Yêu từ hồi hai đứa còn chơi nhảy lò cò, cho đến khi cô ấy lên thành phố, yêu người khác, có con với người khác.\n\n'
 'Anh không oán trách. Anh về làng, làm thầy giáo, chăm sóc đứa con gái của cô như chăm con mình.\n\n'
 'Rồi đứa bé ấy lớn lên. Nó có đôi mắt giống hệt mẹ. Và nó yêu anh, bằng một tình yêu mà mẹ nó chưa bao giờ trao cho anh.\n\n'
 'Ngay lúc ấy, anh xách va li, lặng lẽ rời khỏi ngôi làng.\n\n'
 'Đó là Mắt biếc của Nguyễn Nhật Ánh. Hôm nay, chúng ta sẽ đi trọn câu chuyện để trả lời một câu hỏi: vì sao Ngạn bỏ đi đúng lúc anh được yêu, và đó là sự cao thượng, hay là một cuộc chạy trốn.',
 'Đồi sim tím; Ngạn và Hà Lan nhỏ nhảy lò cò; Hà Lan lên xe đi; Ngạn thầy giáo; Trà Long lớn nhìn Ngạn; Ngạn xách va li ra đầu làng.', 'Gió, chim'),
(2, 'Giới thiệu', 'Nguyễn Nhật Ánh và làng Đo Đo',
 'Chào mừng các bạn đến với Bình phẩm văn học.\n\n'
 'Nguyễn Nhật Ánh sinh năm 1955 ở làng Đo Đo, xã Bình Quế, huyện Thăng Bình, tỉnh Quảng Nam. Ông nổi tiếng là nhà văn của tuổi thơ và tuổi mới lớn, với gần một trăm đầu sách.\n\n'
 'Làng Đo Đo không chỉ là quê ông. Nó còn là nơi diễn ra câu chuyện hôm nay, với đồi sim tím, con suối nhỏ và những mái nhà nép dưới lũy tre.\n\n'
 'Mắt biếc được in lần đầu năm 1990, và đến nay đã tái bản hàng chục lần. Năm 2019, đạo diễn Victor Vũ đưa truyện lên màn ảnh rộng, và bộ phim đã làm cả một thế hệ khán giả rơi nước mắt.\n\n'
 'Nhưng phim và sách có những chỗ khác nhau, nhất là ở đoạn kết. Hôm nay, chúng ta sẽ đi theo bản gốc.',
 'Người dẫn chuyện; làng Đo Đo dưới lũy tre; đồi sim tím; cuốn sách Mắt biếc.', 'Gió, chim'),
(3, 'Trước khi bắt đầu', 'Một lưu ý nhỏ',
 'Video này kể lại toàn bộ tiểu thuyết, kể cả đoạn kết.\n\n'
 'Phần bình phẩm là góc nhìn riêng của mình. Nếu bạn đọc khác đi, hãy để lại suy nghĩ của bạn ở phần bình luận nhé.',
 'Nhãn lưu ý; ô bình luận.', 'Gió nhẹ'),
(4, 'Tóm tắt 1', 'Cậu bé không có bạn gái',
 'Người kể chuyện là Ngạn. Hồi nhỏ, Ngạn là một cậu bé lủi thủi, không có bạn gái nào.\n\n'
 'Người gần gũi nhất với cậu là bà nội. Bà hay nằm trên chiếc sập, miệng nhai trầu, tay phe phẩy chiếc quạt mo cau. Mỗi lần bị ba đánh, Ngạn lại chạy đến bên bà mếu máo.\n\n'
 'Bà kể chuyện cho cậu nghe. Toàn những chuyện cũ, Ngạn đã thuộc lòng. Vậy mà lần nào cậu cũng nằm nghe say sưa như lần đầu, vì giọng kể của bà dịu dàng và đầy trìu mến.\n\n'
 'Rồi Hà Lan xuất hiện trong đời Ngạn. Một cô bé có đôi mắt rất lạ, đôi mắt mà sau này cả câu chuyện sẽ lấy làm tên: mắt biếc.',
 'Ngạn nhỏ mếu máo chạy đến bên bà nội nằm trên sập nhai trầu, quạt mo cau; bà kể chuyện; cận đôi mắt biếc của Hà Lan nhỏ.', 'Gió, quạt'),
(5, 'Tóm tắt 2', 'Tuổi thơ ở Đo Đo',
 'Ngạn và Hà Lan học chung lớp với cô Thung ở ngôi trường làng. Hai đứa đi học cùng nhau, về cùng nhau, chơi cùng nhau.\n\n'
 'Với bọn con trai, Ngạn chơi đánh bi, đá bóng. Nhưng với Hà Lan, cậu phải chơi nhảy lò cò, ô quan, đánh chuyền, toàn trò con gái. Không chơi thì Hà Lan giận, nghỉ chơi với cậu.\n\n'
 'Có lần cô Thung sai Ngạn đi lấy ly nước. Cậu làm đổ bớt dọc đường. Hà Lan đỡ lấy ly nước như đỡ một niềm hạnh phúc lớn lao, rồi lại làm đổ thêm chút nữa trước khi đặt lên bàn cô.\n\n'
 'Lớn hơn một chút, hai đứa hay vào rừng sim hái trái, ngồi trên một tảng đá cũ trò chuyện. Ngạn đem những chuyện bà kể ra kể lại cho Hà Lan nghe. Hà Lan nghe say sưa, đôi mắt mở to.\n\n'
 'Tuổi thơ của Ngạn, nếu phải gói lại trong một hình ảnh, thì đó là đôi mắt của Hà Lan dưới tán sim tím.',
 'Lớp học trường làng với cô Thung; Ngạn và Hà Lan nhảy lò cò; ly nước sóng sánh; hai đứa ngồi trên tảng đá giữa rừng sim.', 'Trẻ con cười, gió'),
(6, 'Tóm tắt 3', 'Lời của bà nội',
 'Bà nội Ngạn quý Hà Lan. Nhưng có lần, nhìn cô bé, bà buông một câu mà Ngạn nhớ mãi: con bé này rồi sẽ khổ.\n\n'
 'Ngạn khi ấy không hiểu. Cậu chỉ thấy Hà Lan xinh, thấy đôi mắt ấy đẹp. Cậu không biết rằng sắc đẹp, ở một cô gái quê sắp phải ra thành phố, đôi khi lại là một thứ mang theo nhiều rủi ro.\n\n'
 'Lời của bà, như một lời tiên tri nhỏ, treo lơ lửng trên toàn bộ câu chuyện về sau.',
 'Bà nội ngồi sập nhìn theo Hà Lan nhỏ chạy ra ngõ, mặt trầm ngâm.', 'Gió'),
(7, 'Bình phẩm 1', 'Đo Đo, một khu vườn địa đàng',
 'Mình muốn dừng lại ở phần tuổi thơ một chút, vì nó là chìa khóa của cả cuốn sách.\n\n'
 'Đo Đo trong Mắt biếc gần như một khu vườn địa đàng. Ở đó có đồi sim, có suối, có bà nội kể chuyện, có cô giáo hiền lành. Ở đó, Ngạn và Hà Lan bình đẳng tuyệt đối. Cậu chiều theo những trò con gái, cô bé nghe cậu kể chuyện. Không ai hơn ai.\n\n'
 'Và như mọi khu vườn địa đàng trong văn chương, nó tồn tại là để bị đánh mất. Phần còn lại của cuốn sách là câu chuyện của một người cứ mãi tìm đường quay về khu vườn ấy.\n\n'
 'Hãy nhớ điều này, vì nó sẽ giúp ta hiểu đoạn kết.',
 'Ẩn dụ: làng Đo Đo trong một khung tròn sáng như khu vườn, bên ngoài là thành phố xám.', 'Gió nhẹ'),
(8, 'Tóm tắt 4', 'Lên thành phố',
 'Hết tiểu học, cả hai lên thành phố học tiếp.\n\n'
 'Hà Lan ở nhà bà cô, chị cả trong họ, một gia đình khá giả. Chồng bà có hãng làm vỏ xe. Bà cô cưng Hà Lan như một thiên thần. Đồ ăn, quần áo, giày dép, tiền tiêu vặt, Hà Lan không thiếu thứ gì.\n\n'
 'Còn Ngạn thì ở trọ trong nhà một bà cụ, sống đạm bạc. Chiều chiều, cậu theo bà cụ ra vườn hái rau dền, lơ đãng nghe bà than vãn những chuyện mà cậu đã thuộc làu. Những chiều cuối tuần, hai đứa vẫn ngồi chung chiếc xe gắn máy xình xịch của ba Ngạn về làng.\n\n'
 'Rồi một năm, chú của Hà Lan mua cho cô một chiếc xe đạp mới tinh. Từ đó, hai đứa không còn ngồi chung xe về quê nữa.\n\n'
 'Một chiếc xe đạp thôi. Nhưng đó là vết nứt đầu tiên.',
 'Nhà bà cô giàu có ở thành phố; Ngạn trong phòng trọ đơn sơ; hai đứa ngồi chung xe gắn máy của ba Ngạn; Hà Lan đạp xe đạp mới, Ngạn đứng nhìn.', 'Phố, xe máy'),
(9, 'Tóm tắt 5', 'Chàng Trương Chi với cây đàn',
 'Không còn Hà Lan bên cạnh, Ngạn mới nhận ra mình nhớ cô đến thế nào.\n\n'
 'Cậu sắm một cuốn sổ tay, chép đầy những bài thơ tình. Cậu mua một cây đàn ghi ta. Tối tối, cậu ôm đàn ngồi trước hiên nhà trọ, gảy tưng tưng, hát những bài hát về một tình yêu xa vời.\n\nBà cụ chủ nhà nghĩ cậu bị điên. Cậu chỉ cười.\n\n'
 'Ngạn tự ví mình là chàng Trương Chi, anh chàng lái đò hát hay mà không bao giờ với tới được người con gái lầu son.\n\n'
 'Từ năm lớp mười, Hà Lan học trường Nữ. Chiều chiều, Ngạn đạp xe đến đứng lóng ngóng trước cổng trường chờ cô ra. Rồi cô đạp xe phía trước, cậu lẽo đẽo phía sau, cách một quãng xa, như hai người xa lạ.\n\n'
 'Phải đi khỏi cổng trường một đoạn thật xa, Ngạn mới dám đạp lên đi song song với Hà Lan.',
 'Ngạn chép thơ vào sổ tay; đêm, ôm đàn ghi ta trước hiên nhà trọ; cổng trường Nữ, Hà Lan áo dài trắng dắt xe ra; Ngạn đạp xe lẽo đẽo phía sau.', 'Đàn ghi ta, phố đêm'),
(10, 'Bình phẩm 2', 'Người luôn đạp xe phía sau',
 'Hình ảnh Ngạn đạp xe lẽo đẽo phía sau Hà Lan, với mình, là hình ảnh đúng nhất về nhân vật này.\n\n'
 'Ngạn yêu, nhưng luôn yêu từ phía sau. Cậu chép thơ của người khác thay vì nói lời của mình. Cậu tự nhận vai Trương Chi, một vai đã được định sẵn là thua, trước khi cuộc chơi bắt đầu.\n\n'
 'Có thể nói, Ngạn yêu Hà Lan, nhưng cũng yêu luôn cả nỗi buồn của việc yêu Hà Lan. Cây đàn, cuốn sổ thơ, cái cổng trường Nữ, tất cả đều là những cách để giữ tình yêu ở khoảng cách an toàn.\n\n'
 'Và trong tình yêu, người cứ đứng ở khoảng cách an toàn thì thường không bao giờ bị từ chối, nhưng cũng không bao giờ được chọn.\n\nMình không trách Ngạn. Ai từng mười lăm, mười sáu tuổi, ai từng thích một người mà không dám nói, đều hiểu cái cảm giác ấy. Chỉ là, với Ngạn, cái tuổi mười lăm ấy kéo dài gần như suốt cả cuộc đời.',
 'Ẩn dụ: hai chiếc xe đạp trên con đường dài, khoảng cách giữa hai người như một vạch kẻ.', 'Gió nhẹ'),
(11, 'Tóm tắt 6', 'Dũng',
 'Rồi Dũng xuất hiện.\n\n'
 'Dũng là con nhà khá giả ở thành phố, đi chiếc xe Yamaha, có đai đen karate, ăn nói tự tin. Dũng có tiếng đào hoa, hết thích cô này lại thích cô khác.\n\n'
 'Hà Lan phải lòng Dũng. Những buổi tối, cô ngồi sau chiếc Yamaha của Dũng đi chơi. Còn Ngạn, chỉ biết đứng nhìn.\n\n'
 'Chuyện của hai người cứ lúc hợp lúc tan. Dũng bỏ Hà Lan đi theo cô gái khác, rồi lại quay về, rồi lại bỏ đi. Mỗi lần như thế, Hà Lan lại buồn, và Ngạn lại đau theo.',
 'Dũng dựng xe Yamaha trước cổng; Hà Lan ngồi sau xe Dũng phóng đi; Ngạn đứng bên đường nhìn theo.', 'Xe máy, phố'),
(12, 'Tóm tắt 7', 'Trận đánh ở bãi cỏ ngoại ô',
 'Một lần, khi biết Dũng lại bỏ Hà Lan để chạy theo một cô gái tên Bích Hoàng, Ngạn không chịu được nữa.\n\n'
 'Cậu hẹn Dũng ra một bãi cỏ vắng ở ngoại ô, gần cây cầu đá. Ngạn trách Dũng bạc tình. Dũng không những không nhận lỗi, còn cười cợt, bảo nếu thương thì Ngạn cứ việc giữ lấy Hà Lan.\n\n'
 'Ngạn đấm Dũng. Hai người lao vào nhau. Dũng có võ, Ngạn thì không. Cậu bị đánh nhừ tử, nhưng vẫn cứ lao vào, mãi đến khi trời tối, khiến chính Dũng cũng phải ngạc nhiên.\n\n'
 'Về nhà, Ngạn nói với mọi người là mình bị xe đụng. Ngay cả với Hà Lan, cậu cũng chỉ bảo mình bị té.\n\n'
 'Hà Lan lấy dầu xoa lên những vết bầm cho cậu. Rồi Ngạn chợt hiểu ra: cô mang theo chai dầu ấy là để những tối đi chơi với Dũng khỏi bị trúng gió.',
 'Bãi cỏ ngoại ô gần cầu đá lúc chiều tà; hai người đối mặt; xô xát (không máu); Ngạn nằm trên cỏ dưới trời sao; Hà Lan xoa dầu lên vết bầm cho Ngạn.', 'Gió, côn trùng'),
(13, 'Bình phẩm 3', 'Hà Lan có phụ bạc không?',
 'Đọc đến đây, nhiều người sẽ trách Hà Lan. Cô có một người yêu mình hết lòng ngay bên cạnh, lại đi chọn một kẻ đào hoa.\n\n'
 'Nhưng mình nghĩ Nguyễn Nhật Ánh không viết Hà Lan như một kẻ phụ bạc. Ông viết cô như một cô gái quê bị thành phố cuốn đi. Mẹ Hà Lan sau này có một câu rất hay: con bé rời làng như một cái cây bị bật rễ.\n\n'
 'Ở thành phố, Ngạn là quá khứ, là đồi sim, là những câu chuyện cổ tích. Dũng là hiện tại, là tốc độ, là ánh đèn. Một cô gái mười sáu, mười bảy tuổi chọn cái mới, cái rực rỡ, thì cũng là điều dễ hiểu.\n\n'
 'Và còn một điều nữa. Ngạn chưa bao giờ thật sự nói ra. Hà Lan biết Ngạn quý mình, nhưng cái quý ấy bị giấu sau cây đàn và những bài thơ chép lại. Ta khó trách một người đã không chọn điều mà họ chưa từng được hỏi.\n\nHà Lan, theo mình, là một nhân vật đáng thương hơn đáng trách. Lời bà nội Ngạn năm xưa đã thành sự thật: cô khổ thật, và cái khổ ấy đến từ chính những thứ từng làm cô rực rỡ.',
 'Ẩn dụ: cái cây bật rễ khỏi đất làng, rễ lơ lửng; một bên là đồi sim, một bên là phố đèn.', 'Gió nhẹ'),
(14, 'Tóm tắt 8', 'Hà Lan có con',
 'Rồi chuyện lớn xảy ra. Năm ấy, Hà Lan mới chừng mười bảy tuổi. Cô bỏ học mấy tháng liền mà không ai biết lý do.\n\n'
 'Bà cô của Hà Lan gọi Ngạn đến, kể cho cậu nghe sự thật, và dặn cậu giữ kín: Hà Lan đang có mang, cha đứa bé là Dũng. Dũng hứa sẽ cưới cô sau kỳ thi.\n\n'
 'Ngạn nghe mà đau. Nhưng cậu vẫn thấy nhẹ lòng thay cho Hà Lan, vì ít ra cô sẽ có một đám cưới.\n\n'
 'Ngạn học xong, quyết định về làng dạy học. Trước ngày đi, cậu ghé thăm Hà Lan. Cô đã có mang gần năm tháng, mặc chiếc áo bầu rộng thùng thình. Nghe Ngạn sắp đi xa, cô buồn thiu, nói rằng Ngạn đi rồi, cô không còn biết trò chuyện với ai.',
 'Bà cô ngồi sập kể chuyện, Ngạn ngồi nghe sững sờ; Ngạn đến thăm Hà Lan mặc áo bầu bên cửa sổ; Hà Lan buồn.', 'Phố, gió'),
(15, 'Tóm tắt 9', 'Thầy giáo làng',
 'Ngạn về Đo Đo, dạy học ở chính ngôi trường tiểu học năm nào. Cậu trở thành đồng nghiệp của cô Thung, của những thầy cô từng dạy mình. Thầy Phu già đến mức không nhận ra cậu, phải nghe xưng tên mới nhớ.\n\n'
 'Ít lâu sau, Hà Lan sinh một bé gái, đặt tên là Trà Long. Ngạn viết thư thăm hỏi hai mẹ con. Cậu không hỏi một lời nào về Dũng. Hà Lan cũng không nhắc đến Dũng.\n\n'
 'Đám cưới năm xưa không bao giờ diễn ra. Người cha của đứa bé không có mặt trong đời hai mẹ con.\n\n'
 'Trà Long được đưa về làng sống với ông bà ngoại. Còn Hà Lan ở lại thành phố.',
 'Ngạn đứng lớp ở trường làng, cô Thung chào mừng; thầy Phu kéo kính nhìn; Ngạn ngồi viết thư dưới đèn; ông bà ngoại bế bé Trà Long.', 'Trẻ con học bài, gió'),
(16, 'Tóm tắt 10', 'Chú Ngạn và bé Trà Long',
 'Trà Long lớn lên trong vòng tay của ông bà ngoại, và của chú Ngạn.\n\n'
 'Ngạn chăm sóc con bé như con mình. Cậu dẫn nó vào rừng sim hái trái, len lỏi giữa những bụi sim hoa tím, cũng là len lỏi giữa những kỷ niệm của chính mình.\n\n'
 'Thỉnh thoảng, Hà Lan về làng thăm con. Mỗi lần về, cô chỉ quanh quẩn trong nhà, không đi đâu. Trà Long đòi mẹ và chú Ngạn dẫn vào rừng sim chơi. Hà Lan chỉ thở dài, liếc nhìn Ngạn. Ngạn hiểu, Hà Lan giờ đã khác.\n\n'
 'Một hôm, Trà Long nắm tay Ngạn, hỏi về mẹ, rồi hỏi về ba. Câu trả lời của Ngạn không làm con bé tin. Nó gục đầu vào cánh tay Ngạn, khóc rấm rứt. Tiếng khóc của nó, như Ngạn nói, xuyên thẳng qua ngực anh.',
 'Ngạn dẫn bé Trà Long đi giữa rừng sim; Hà Lan về làng ngồi trong nhà; Trà Long nắm tay Ngạn hỏi; Trà Long gục đầu vào tay Ngạn khóc.', 'Gió, chim'),
(17, 'Bình phẩm 4', 'Người cha không phải cha',
 'Ở phần này, Ngạn hiện ra đẹp nhất. Một người đàn ông trẻ, không vợ, không con, lặng lẽ làm cha cho đứa con của người con gái mình yêu, với kẻ tình địch đã từng đánh mình nhừ tử.\n\n'
 'Nhưng nếu nhìn kỹ hơn, ta sẽ thấy một điều hơi khác. Ngạn không chỉ chăm Trà Long. Ngạn còn dẫn con bé đi lại đúng những con đường mình từng đi với Hà Lan. Rừng sim, tảng đá, con suối.\n\n'
 'Anh vừa là một người cha tốt, vừa là một người đang dùng đứa trẻ để sống lại tuổi thơ của chính mình.\n\n'
 'Hai điều ấy không loại trừ nhau. Và chính sự lẫn lộn đó sẽ dẫn tới đoạn kết.\n\nCũng cần nói thêm, Ngạn chọn về làng không chỉ vì yêu nghề dạy học. Đo Đo là nơi duy nhất mà Hà Lan vẫn còn là Hà Lan của tuổi thơ. Về làng, với Ngạn, là một cách ở lại bên Hà Lan, dù cô không còn ở đó.',
 'Ẩn dụ: hai bóng đi trên cùng một lối mòn rừng sim: bóng Ngạn nhỏ với Hà Lan, và Ngạn lớn với Trà Long.', 'Gió nhẹ'),
(18, 'Tóm tắt 11', 'Trà Long lớn lên',
 'Lớn lên, Trà Long cũng lên thành phố học, ở nhà bà cô, đi lại đúng con đường của mẹ ngày xưa.\n\n'
 'Nhưng con bé khác mẹ. Nó chẳng ham chơi, suốt ngày chúi đầu vào tập vở, chỉ mong mau ra trường để về lại Đo Đo.\n\n'
 'Những mùa hè, Trà Long về làng. Ngạn và nó ngồi bên bờ suối Lá câu cá, nhìn những cánh hoa rụng trôi lững lờ theo dòng nước. Hai chú cháu vào rừng sim, đi qua những lối cũ.\n\n'
 'Ngạn thấy mùa hè tươi đẹp mà Hà Lan đã làm mất của mình, gần hai mươi năm sau, Trà Long lại mang về, đầy đủ và tươi thắm như xưa.',
 'Trà Long thiếu nữ ngồi học dưới đèn ở nhà bà cô; mùa hè, Ngạn và Trà Long ngồi câu cá bên suối Lá; cánh hoa trôi.', 'Suối, chim'),
(19, 'Tóm tắt 12', 'Tiếng đàn và tin cưới',
 'Rồi Ngạn nghe tin Hà Lan đi lấy chồng. Anh không đến dự đám cưới. Anh chỉ gửi một món quà, và thầm mong người chồng ấy sẽ là một người tử tế, không giống những người đàn ông đã đi qua đời cô.\n\n'
 'Những đêm buồn, Ngạn lại ôm đàn hát những bài hát về mùa hè đã mất và tình yêu đã qua.\n\n'
 'Trà Long ngồi nghe. Một hôm, con bé xin anh đừng hát những bài ấy nữa. Nó nói tiếng hát của chú làm nó sợ.\n\n'
 'Ngạn cất cây đàn đi. Lần đầu tiên, có người không muốn anh ôm mãi nỗi buồn của mình.',
 'Ngạn cầm thiệp cưới đứng lặng; đêm, Ngạn ôm đàn hát trước hiên; Trà Long ngồi bên, đặt tay lên cần đàn xin dừng; Ngạn cất đàn.', 'Đàn ghi ta, dế'),
(20, 'Tóm tắt 13', 'Tảng đá cũ',
 'Trà Long học xong, về hẳn Đo Đo. Con bé nói nó sẽ ở lại làng.\n\n'
 'Một lần vào rừng sim, Trà Long bị gai đâm vào ngón tay. Ngạn cầm lấy tay nó, khẽ hút giọt máu nhỏ ra.\n\n'
 'Rồi hai người ngồi trên tảng đá cũ, đúng tảng đá năm xưa Ngạn từng ngồi với Hà Lan. Họ ôm nhau, và suýt nữa thì hôn nhau.\n\n'
 'Trà Long nói với Ngạn rằng nó không phải là một giấc mơ, rằng nó sẽ luôn ở bên anh.',
 'Rừng sim: Trà Long bị gai đâm, Ngạn cầm tay con bé; hai người ngồi trên tảng đá cũ, ôm nhau; bóng mờ Ngạn nhỏ và Hà Lan nhỏ trên cùng tảng đá.', 'Gió, chim'),
(21, 'Tóm tắt 14', 'Buổi sáng rời làng',
 'Đêm đó, Ngạn không ngủ.\n\n'
 'Anh nhận ra tình cảm của mình dành cho Trà Long đã quấn chặt vào tình yêu với Hà Lan, đến mức chính anh cũng không tách ra được. Anh không biết mình đang yêu Trà Long, hay đang yêu đôi mắt của mẹ nó trên gương mặt nó.\n\n'
 'Và anh quyết định ra đi. Sáng hôm sau, anh sẽ rời khỏi Đo Đo.\n\n'
 'Anh hình dung ra nỗi buồn của Trà Long khi biết tin. Anh chỉ mong con bé đừng khóc.\n\n'
 'Câu chuyện khép lại ở đó. Một người đàn ông, một chiếc va li, và một ngôi làng phía sau lưng.',
 'Đêm, Ngạn ngồi bên cửa sổ không ngủ; khuôn mặt Trà Long và Hà Lan chồng lên nhau; sáng sớm, Ngạn xách va li ra đầu làng, ngoái nhìn lại.', 'Dế, gà gáy'),
(22, 'Bình phẩm 5', 'Cao thượng hay chạy trốn?',
 'Đến đây là câu hỏi lớn nhất: Ngạn bỏ đi là cao thượng, hay là chạy trốn?\n\n'
 'Nhìn theo cách thứ nhất, đó là một lựa chọn tử tế. Ngạn biết mình không yêu Trà Long như một người riêng biệt. Anh thấy Hà Lan trong con bé. Ở lại và đáp lại tình yêu của Trà Long, tức là biến con bé thành một cái bóng thay thế cho mẹ nó. Bỏ đi, là trả lại cho Trà Long quyền được yêu như chính nó.\n\n'
 'Có những độc giả còn thấy thương Trà Long hơn cả, vì cô dường như chỉ là một phiên bản khác của Hà Lan trong mắt Ngạn.\n\n'
 'Nhưng nhìn theo cách thứ hai, đó lại là cuộc chạy trốn quen thuộc của Ngạn. Suốt đời, anh yêu từ phía sau, yêu từ xa, yêu qua thơ và qua đàn. Khi tình yêu thật sự đến gần, ngồi ngay bên cạnh trên tảng đá, anh lại bỏ chạy. Vì một tình yêu thật đòi hỏi anh phải buông Hà Lan ra, mà điều đó anh không làm được.\n\n'
 'Mình nghĩ cả hai đều đúng. Và chính vì thế, đoạn kết này ám ảnh người đọc suốt hơn ba mươi năm qua.',
 'Ẩn dụ: con đường chia hai nhánh ở đầu làng: một nhánh có nhãn "cao thượng", một nhánh có nhãn "chạy trốn"; Ngạn đứng giữa.', 'Gió nhẹ'),
(23, 'Bình phẩm 6', 'Đôi mắt được truyền lại',
 'Hãy để ý cái tên của cuốn sách. Không phải Ngạn, không phải Hà Lan. Mà là Mắt biếc.\n\n'
 'Đôi mắt ấy đi từ mẹ sang con. Và Ngạn yêu đôi mắt ấy, ở cả hai người. Có thể nói, thứ Ngạn yêu suốt đời không hẳn là một con người, mà là một ánh nhìn của tuổi thơ, ánh nhìn của cô bé ngồi nghe chuyện trên tảng đá giữa rừng sim.\n\n'
 'Hà Lan lớn lên, đổi khác, và ánh nhìn ấy mất đi. Trà Long mang nó trở lại. Nhưng Ngạn hiểu, ánh nhìn trên gương mặt Trà Long là của Trà Long, không phải của tuổi thơ anh.\n\n'
 'Có lẽ điều đau nhất trong Mắt biếc không phải là mất một người. Mà là nhận ra người mình yêu nhất, thật ra đã ở lại trong quá khứ.\n\nVà khi hiểu ra điều đó, Ngạn mới thấy, nếu ở lại, anh sẽ bắt Trà Long phải sống trong cái bóng của một người mà nó không bao giờ có thể trở thành.',
 'Ẩn dụ: đôi mắt biếc cận cảnh, trong đó phản chiếu rừng sim và hai đứa trẻ.', 'Gió nhẹ'),
(24, 'Bình phẩm 7', 'Vì sao ai cũng thấy mình trong Mắt biếc',
 'Mắt biếc không có phản diện thật sự, không có bi kịch dữ dội. Thế mà ba mươi năm qua, hết thế hệ này đến thế hệ khác vẫn khóc khi đọc nó.\n\n'
 'Mình nghĩ lý do rất giản dị. Ai trong chúng ta cũng từng có một Hà Lan. Một người mình thương mà không dám nói, một người đã đi mất trước khi mình kịp lớn. Và ai cũng từng có một Đo Đo, một nơi mà mình biết sẽ không bao giờ quay lại được như xưa.\n\n'
 'Nguyễn Nhật Ánh không kể một chuyện tình phi thường. Ông kể một chuyện tình rất thường, rất quê, rất thật. Và chính vì thế, nó ở lại với người đọc lâu đến vậy.\n\nKhi đưa truyện lên phim, đạo diễn Victor Vũ đã thay đổi một phần trình tự kể và tạo ra một đoạn kết khác. Nếu bạn mới chỉ xem phim, mình nghĩ đọc lại cuốn sách sẽ cho bạn một Ngạn trầm lặng và day dứt hơn rất nhiều.',
 'Ẩn dụ: nhiều khung cửa sổ, sau mỗi khung là một người đọc lặng lẽ cầm cuốn sách.', 'Lật sách'),
(25, 'Kết', 'Hẹn gặp lại',
 'Vậy, vì sao Ngạn bỏ đi đúng lúc anh được yêu?\n\n'
 'Mình nghĩ vì lần đầu tiên trong đời, anh phải chọn giữa quá khứ và hiện tại. Giữa cô bé ngồi trên tảng đá năm xưa, và cô gái đang ngồi bên anh bây giờ. Và anh không đủ can đảm để chọn hiện tại, nhưng cũng đủ tử tế để không biến hiện tại thành cái bóng của quá khứ.\n\n'
 'Cao thượng hay chạy trốn, có lẽ là cả hai. Như phần lớn những lựa chọn quan trọng trong đời.\n\n'
 'Nếu có dịp, bạn hãy tìm đọc bản gốc. Còn bạn, nếu là Ngạn, bạn sẽ ở lại hay ra đi? Hãy chia sẻ ở phần bình luận nhé.\n\n'
 'Nếu thấy video này có ích, hãy đăng ký kênh Bình phẩm văn học để cùng mình đọc những câu chuyện tiếp theo.\n\n'
 'Còn mình, mình vẫn nhớ hình ảnh người đàn ông xách va li ra đầu làng buổi sớm, sau lưng là đồi sim tím, và một đôi mắt biếc đang ngủ yên trong ngôi nhà nhỏ. Hẹn gặp lại các bạn.',
 'Người dẫn chuyện; đầu làng buổi sớm, Ngạn xách va li đi xa; đồi sim tím sau lưng.', 'Gió, gà gáy'),
]
