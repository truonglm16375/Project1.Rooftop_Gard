import os
import zipfile

def build_docx(output_path):
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-officedocument.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""

    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

    document_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""

    styles = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>
        <w:sz w:val="26"/>
        <w:szCs w:val="26"/>
        <w:lang w:val="vi-VN"/>
      </w:rPr>
    </w:rPrDefault>
    <w:pPrDefault>
      <w:pPr>
        <w:spacing w:line="276" w:lineRule="auto" w:after="120"/>
      </w:pPr>
    </w:pPrDefault>
  </w:docDefaults>
</w:styles>"""

    def escape(t):
        return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

    def p(text="", bold=False, italic=False, size=26, align="left", color="000000", space_after=120, space_before=0):
        jc = f'<w:jc w:val="{align}"/>' if align != "left" else ""
        sp = f'<w:spacing w:before="{space_before}" w:after="{space_after}" w:line="276" w:lineRule="auto"/>'
        rPr = f'<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'
        if bold: rPr += '<w:b/><w:bCs/>'
        if italic: rPr += '<w:i/><w:iCs/>'
        if color != "000000": rPr += f'<w:color w:val="{color}"/>'
        return f'<w:p><w:pPr>{jc}{sp}</w:pPr><w:r><w:rPr>{rPr}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>'

    def p_code(code_str):
        lines = code_str.strip().split("\n")
        xml = ""
        for line in lines:
            xml += (
                '<w:p><w:pPr>'
                '<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>'
                '<w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/>'
                '<w:ind w:left="400"/>'
                '</w:pPr><w:r><w:rPr>'
                '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/>'
                '<w:sz w:val="20"/><w:szCs w:val="20"/><w:color w:val="1F3763"/>'
                f'</w:rPr><w:t xml:space="preserve">{escape(line)}</w:t></w:r></w:p>'
            )
        xml += '<w:p><w:pPr><w:spacing w:before="60" w:after="60"/></w:pPr></w:p>'
        return xml

    def p_bullet(title, desc="", size=26, bold_title=True):
        rPr_title = f'<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'
        if bold_title: rPr_title += '<w:b/><w:bCs/>'
        rPr_desc = f'<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'

        runs = f'<w:r><w:rPr>{rPr_title}</w:rPr><w:t xml:space="preserve">{escape(title)}</w:t></w:r>'
        if desc:
            runs += f'<w:r><w:rPr>{rPr_desc}</w:rPr><w:t xml:space="preserve">{escape(desc)}</w:t></w:r>'

        return f'<w:p><w:pPr><w:ind w:left="360" w:hanging="360"/><w:spacing w:before="40" w:after="80" w:line="276" w:lineRule="auto"/></w:pPr><w:r><w:rPr>{rPr_title}</w:rPr><w:t xml:space="preserve">•  </w:t></w:r>{runs}</w:p>'

    body_xml = []
    # Header
    body_xml.append(p("ĐẠI HỌC BÁCH KHOA HÀ NỘI", bold=True, size=28, align="center", space_after=60))
    body_xml.append(p("TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", bold=True, size=28, align="center", space_after=140))
    body_xml.append(p("---------------------------------------", align="center", space_after=200))

    # Title
    body_xml.append(p("BÁO CÁO TIẾN ĐỘ TUẦN 3", bold=True, size=36, align="center", color="C00000", space_after=200))

    # Metadata
    body_xml.append(p("Học phần: Project 1", bold=False, size=26, align="center", space_after=60))
    body_xml.append(p("Giảng viên hướng dẫn: Nguyễn Hoàng Long", bold=False, size=26, align="center", space_after=60))
    body_xml.append(p("Sinh viên thực hiện: Lê Mạnh Trường", bold=True, size=26, align="center", space_after=60))
    body_xml.append(p("Mã số sinh viên: 202416375", bold=True, size=26, align="center", space_after=300))

    # 1. Tên đề tài
    body_xml.append(p("1. Tên đề tài", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p("Xây dựng game 2D mô phỏng trồng cây và nấu ăn: Rooftop Garden (Vườn thượng) trên nền tảng Unity Engine.", space_after=140))

    # 2. Mục tiêu của tuần
    body_xml.append(p("2. Mục tiêu của tuần", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p_bullet("Hoàn thiện cơ chế điều hướng và thoát UI: ", "Triển khai Stack<BaseUIPanel> trong UIManager kết hợp cơ chế đóng bảng khi nhấn phím ESC và khi click ra ngoài cho cả hai không gian Overlay UI và World Space UI."))
    body_xml.append(p_bullet("Xây dựng hệ thống đồng hồ trung tâm (GameClock) và giao diện thời gian: ", "Theo dõi thời gian thực độc lập với tốc độ khung hình, phát sự kiện theo giờ/ngày và hiển thị đồng hồ lên màn hình HUD."))
    body_xml.append(p_bullet("Hoàn thiện hệ thống kho đồ (Inventory) và dữ liệu vật phẩm: ", "Chuẩn hóa SeedData, PlantProductData, ItemStack cùng các phương thức thêm/trừ vật phẩm phục vụ gieo hạt và thu hoạch."))
    body_xml.append(p_bullet("Hoàn thiện vòng đời sinh trưởng của cây trồng: ", "Cập nhật PlantData, tích hợp gói tài nguyên đồ họa từ itch.io và hoàn tất chu kỳ phát triển 6 giai đoạn cùng cơ chế thu hoạch/tái sinh trưởng trong PlantController."))

    # 3. Nội dung thực hiện
    body_xml.append(p("3. Nội dung thực hiện", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("3.1. Điều phối giao diện (UIManager) và 2 hướng tiếp cận Click-outside", bold=True, size=26, space_after=60))
    body_xml.append(p_bullet("Quản lý Stack<BaseUIPanel> trong UIManager: ", "Theo dõi thứ tự các panel đang mở để hỗ trợ đóng lớp trên cùng bằng phím ESC (Input System mới) và đồng bộ vị trí lớp nền chắn (blocker)."))
    body_xml.append(p_bullet("Hướng tiếp cận 1 – Overlay UI với Panel Blocker: ", "Thiết lập một panel blocker có độ mờ (opacity) 30% giúp người chơi dễ nhận biết khi kích hoạt. UIManager tự động điều phối đưa blocker nằm ngay dưới panel trên cùng trong Hierarchy. Khi click vào blocker, sự kiện được lắng nghe thụ động để ẩn panel trên cùng; nếu stack trống thì tắt blocker, ngược lại di chuyển blocker ra ngay sau panel kế tiếp."))
    body_xml.append(p_bullet("Hướng tiếp cận 2 – World Space UI theo dõi con trỏ chuột: ", "Do UIManager chỉ quản lý các Overlay Canvas, với menu thao tác gắn trên từng ô đất (World Space), đã triển khai script WorldSpaceCloseOnOutsideClick.cs kiểm tra vị trí chuột trái trong Update() qua EventSystem.current.RaycastAll; nếu click nằm ngoài vùng uiContainer thì tự động đóng menu."))
    body_xml.append(p_bullet("Lý do tách biệt 2 cơ chế: ", "Cách 1 tận dụng cơ chế lắng nghe sự kiện thụ động của UI Button trên Overlay để giảm tải tính toán; cách 2 giải quyết bài toán không gian World Space không nằm trong phạm vi quản lý của UIManager."))

    body_xml.append(p("3.2. Triển khai bộ đếm thời gian (GameClock) và hiển thị HUD", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Đồng hồ trung tâm GameClock (Singleton): ", "Sử dụng Time.deltaTime * timeScale để tích lũy thời gian chính xác bất kể độ dài frame, đồng thời cho phép điều chỉnh tốc độ trôi thời gian trong game."))
    body_xml.append(p_bullet("Cơ chế phát sự kiện: ", "Phát động OnHourPassed và OnDayPassed khi bước sang giờ mới hoặc ngày mới nhằm thúc đẩy toàn bộ tiến trình sinh trưởng trong game."))
    body_xml.append(p_bullet("Truy xuất và hiển thị thời gian: ", "Xây dựng hàm getTime() trả về mảng int[] {dayCount, hours, minutes}; triển khai ClockController.cs lắng nghe OnHourPassed và gọi getTime() để cập nhật chuỗi hiển thị lên giao diện."))
    body_xml.append(p_bullet("Công cụ hỗ trợ kiểm thử: ", "Bổ sung các phương thức AdvanceHours(int) và SetTime(float) kèm [ContextMenu] để dễ dàng tua nhanh thời gian khi kiểm thử logic cây trồng."))

    body_xml.append(p("3.3. Hoàn thiện hệ thống kho đồ (Inventory)", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Chuẩn hóa dữ liệu vật phẩm: ", "Hoàn thiện các ScriptableObject SeedData và PlantProductData kế thừa từ ItemData; sử dụng ItemStack để đóng gói cặp dữ liệu (ItemData data, int stock)."))
    body_xml.append(p_bullet("Xử lý nhập/xuất kho: ", "Triển khai AddItem(ItemData, int) để cộng dồn vật phẩm (được PlantController gọi khi thu hoạch) và SubtractItem(ItemData, int) trả về giá trị bool giúp kiểm tra số lượng tồn kho trước khi trừ (phục vụ kiểm tra khi SeedButtonUI chọn hạt để trồng)."))

    body_xml.append(p("3.4. Hoàn thiện vòng đời cây trồng (PlantData & PlantController)", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Cấu trúc dữ liệu PlantData (ScriptableObject): ", "Quản lý thông tin chung (Name, icon), mảng giai đoạn PlantStateData[] stateData (struct gắn [Serializable] gồm state, sprite, timeNeeded để cấu hình trực tiếp trên Inspector) và đặc tính cây (canRegrow, minYield, maxYield, plantProduct)."))
    body_xml.append(p_bullet("Tích hợp tài nguyên đồ họa: ", "Tìm kiếm gói asset miễn phí trên nền tảng itch.io và gán các sprite tương ứng vào từng giai đoạn trong PlantData."))
    body_xml.append(p_bullet("Cập nhật vòng đời 6 giai đoạn: ", "Điều chỉnh enum PlantState khớp với bộ asset gồm: Seed -> Sprout -> Growing1 -> Growing2 -> Growing3 -> Mature."))
    body_xml.append(p_bullet("Cơ chế tăng trưởng và thu hoạch: ", "PlantController đăng ký lắng nghe GameClock.OnHourPassed để chạy hàm Grow(), tính toán dựa trên hoursDelta và hoursNeededForNextState. Khi đạt trạng thái mới, sự kiện OnPlantStateChanged được kích hoạt và SpriteRenderer lấy ảnh qua GetSpriteforState(). Sau khi Harvest(), nếu canRegrow = true cây quay về trạng thái Growing3; ngược lại đối tượng plant bị tắt (SetActive(false)) cho tới khi GieoHat() được gọi lại."))

    # 4. Kết quả đạt được
    body_xml.append(p("4. Kết quả đạt được", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("4.1. Điều phối Blocker trong UIManager và xử lý World Space", bold=True, size=26, space_after=60))
    body_xml.append(p("UIManager đã kiểm soát chính xác thứ tự hiển thị của lớp blocker (opacity 30%) nằm ngay dưới panel trên cùng trong stack, đồng thời Script WorldSpaceCloseOnOutsideClick xử lý mượt mà việc đóng menu ô đất khi người chơi nhấn ra ngoài."))
    body_xml.append(p_code("""// Đặt Blocker nằm ngay dưới Panel trên cùng trong UIManager.cs
private void UpdateBlockerBehind(BaseUIPanel targetPanel)
{
    blocker.SetActive(true);
    targetPanel.transform.SetAsLastSibling();
    int targetIndex = targetPanel.transform.GetSiblingIndex();
    blocker.transform.SetSiblingIndex(targetIndex - 1);
}"""))

    body_xml.append(p("4.2. Bộ đếm thời gian GameClock và hiển thị HUD", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("Hệ thống thời gian chạy ổn định theo Time.deltaTime * timeScale, tự động chuyển ngày/giờ, kích hoạt sự kiện OnHourPassed/OnDayPassed và cập nhật đồng hồ trên màn hình chính thông qua ClockController."))
    body_xml.append(p_code("""// Trả về mảng [Ngày, Giờ, Phút] trong GameClock.cs
public int[] getTime()
{
    int totalMinutes = Mathf.FloorToInt(timePassed);
    int hours = (totalMinutes / 60) % 24;
    int minutes = totalMinutes % 60;
    return new int[] { dayCount, hours, minutes };
}"""))

    body_xml.append(p("4.3. Kho đồ (Inventory) với AddItem và SubtractItem", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("Inventory đã hỗ trợ đầy đủ việc cộng dồn nông sản khi thu hoạch và kiểm tra tồn kho an toàn (trả về true/false) trước khi trừ vật phẩm."))
    body_xml.append(p_code("""// Kiểm tra và trừ vật phẩm an toàn trong Inventory.cs
public bool SubtractItem(ItemData item, int amount)
{
    foreach (ItemStack slot in slots)
    {
        if (slot.data == item)
        {
            if (slot.stock < amount) return false;
            slot.stock -= amount;
            if (slot.stock == 0) slots.Remove(slot);
            return true;
        }
    }
    return false;
}"""))

    body_xml.append(p("4.4. Vòng đời 6 giai đoạn và cơ chế thu hoạch/tái sinh của PlantController", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("Cây trồng phát triển tự động qua 6 giai đoạn (Seed -> Sprout -> Growing1 -> Growing2 -> Growing3 -> Mature) dựa trên số giờ trôi qua từ GameClock và hỗ trợ thu hoạch theo sản lượng ngẫu nhiên [minYield, maxYield)."))
    body_xml.append(p_code("""// Thu hoạch và xử lý cây tái sinh trong PlantController.cs
public void Harvest()
{
    if (currentState != PlantState.Mature) return;
    Inventory.Instance.AddItem(plantData.plantProduct,
        UnityEngine.Random.Range(plantData.minYield, plantData.maxYield));
    if (plantData.canRegrow)
        ChangePlantState(PlantState.Growing3);
    else
        ClearPlant();
}"""))

    # 5. Minh chứng kết quả (Gợi ý chụp ảnh)
    body_xml.append(p("5. Minh chứng kết quả (Đề xuất danh mục ảnh chụp)", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p("Vì chưa có ảnh chụp thực tế tại thời điểm tổng hợp báo cáo, dưới đây là danh sách các ảnh minh chứng đề xuất chụp từ Unity Editor để chèn vào mục này:"))
    body_xml.append(p_bullet("Hình 1 – Cơ chế Overlay Blocker 30% của UIManager: ", "Ảnh chụp Game View khi mở SeedMenuUI, thể hiện lớp nền blocker mờ 30% phủ phía sau menu và cấu trúc Hierarchy với vị trí Blocker nằm ngay trước panel đang mở."))
    body_xml.append(p_bullet("Hình 2 – Giao diện đồng hồ thời gian (ClockController): ", "Ảnh chụp màn hình Game View hiển thị chữ 'Ngày X - HH:00' trên góc màn hình cùng Inspector của GameClock thể hiện các tùy chọn ContextMenu (Advance Hours, Set Time)."))
    body_xml.append(p_bullet("Hình 3 – Cấu hình PlantData với bộ Sprite từ itch.io: ", "Ảnh chụp Inspector của một file PlantData mẫu (ví dụ: TomatoData) đã điền đủ 6 giai đoạn (Seed, Sprout, Growing1, Growing2, Growing3, Mature), các Sprite tương ứng, minYield/maxYield và plantProduct."))
    body_xml.append(p_bullet("Hình 4 – Chuỗi sinh trưởng của cây trồng trên ô đất: ", "Ảnh chụp ghép (hoặc nhiều ảnh liên tiếp) trên Game View minh họa cây phát triển từ Seed -> Sprout -> Growing1..3 -> Mature khi tua giờ trên GameClock."))
    body_xml.append(p_bullet("Hình 5 – Trạng thái Inventory sau khi thu hoạch: ", "Ảnh chụp Inspector của component Inventory trong Play Mode hiển thị danh sách slots đã được cộng thêm nông sản (PlantProductData) sau khi gọi Harvest()."))

    # 6. Khó khăn và hướng giải quyết
    body_xml.append(p("6. Khó khăn và hướng giải quyết", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("6.1. Các vấn đề kỹ thuật đang gặp phải (Đang xử lý)", bold=True, size=26, space_after=60))
    body_xml.append(p_bullet("Sai lệch kích thước và vị trí của Sprite cây trồng khi chạy thực tế: ", "Khi kéo Sprite từ cửa sổ Project vào Scene thì kích thước hiển thị bình thường, nhưng khi SpriteRenderer của object Plant chạy trong game để hiển thị cây trên ô đất thì kích thước bị phóng to hơn chục lần và vị trí chưa khớp với tâm của Plot."))
    body_xml.append(p_bullet("Phân tích nguyên nhân và hướng khắc phục dự kiến: ", "Nguyên nhân đến từ sự không đồng nhất thông số Pixels Per Unit (PPU) của gói asset mới tải từ itch.io so với hệ lưới Tilemap hiện tại, kết hợp với tỷ lệ Scale trên Transform của đối tượng cha/con và vị trí Pivot của Sprite. Hướng giải quyết tiếp theo là chuẩn hóa lại thông số PPU và Pivot (đặt về Bottom/Center) trong Sprite Editor cho toàn bộ sprite cây trồng, đồng thời căn chỉnh lại tọa độ localPosition của đối tượng Plant trên ô đất."))

    body_xml.append(p("6.2. Các vấn đề kỹ thuật đã giải quyết trong tuần", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p_bullet("Xử lý thoát UI cho cả Overlay và World Space: ", "Khắc phục tình trạng UIManager không thể kiểm soát các World Space Canvas bằng cách tách biệt rõ cơ chế Blocker (thụ động) cho Overlay và RaycastAll trong Update() (WorldSpaceCloseOnOutsideClick) cho World Space."))
    body_xml.append(p_bullet("Đồng bộ hệ thống Input mới (New Input System): ", "Chuyển đổi thao tác đọc phím ESC và vị trí chuột sang Keyboard.current và Mouse.current để tránh lỗi xung đột với cấu hình Input System của dự án."))

    # 7. Kế hoạch tuần tiếp theo
    body_xml.append(p("7. Kế hoạch tuần tiếp theo", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p_bullet("Chuẩn hóa hiển thị Sprite cây trồng: ", "Điều chỉnh Pixels Per Unit (PPU), Pivot và Transform của đối tượng Plant để cây hiển thị đúng kích cỡ và nằm chính xác tại tâm ô đất (Plot)."))
    body_xml.append(p_bullet("Tích hợp kiểm tra trừ hạt giống khi gieo: ", "Kết nối hàm Inventory.Instance.SubtractItem(...) vào SeedButtonUI / PlotController để trừ đúng số lượng hạt khi gieo và chặn thao tác nếu hết hạt."))
    body_xml.append(p_bullet("Triển khai cơ chế tưới nước và trạng thái héo (Withered): ", "Hoàn thiện logic độ ẩm đất, chỉ cho phép cây tăng trưởng khi đã tưới và chuyển sang Withered nếu thiếu nước quá thời gian quy định."))
    body_xml.append(p_bullet("Xây dựng giao diện kho đồ (Inventory UI): ", "Hiển thị trực quan danh sách hạt giống và nông sản thu hoạch được cho người chơi."))

    doc_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {''.join(body_xml)}
    <w:sectPr>
      <w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/>
    </w:sectPr>
  </w:body>
</w:document>"""

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/_rels/document.xml.rels", document_rels)
        z.writestr("word/document.xml", doc_xml)
        z.writestr("word/styles.xml", styles)

    print("Success: Generated DOCX at", output_path)

if __name__ == "__main__":
    out_file = r"e:\Unity st\Projects\Rooftop Gard\Docs\BAO_CAO_TIEN_DO_TUAN_3.docx"
    build_docx(out_file)
