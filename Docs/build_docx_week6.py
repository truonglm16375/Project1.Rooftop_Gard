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
    body_xml.append(p("BÁO CÁO TIẾN ĐỘ TUẦN 6", bold=True, size=36, align="center", color="C00000", space_after=200))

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
    body_xml.append(p_bullet("Xây dựng hệ thống tiền tệ (Money System): ", "Triển khai MoneyManager theo mẫu Singleton để quản lý số dư, giao dịch cộng/trừ tiền, phát sự kiện OnMoneyChanged và hiển thị trực quan trên HUD qua MoneyUI."))
    body_xml.append(p_bullet("Hoàn thiện tính năng Cửa hàng (Shop Feature): ", "Tích hợp nút Cửa hàng trên thanh HUD, xây dựng giao diện ShopUI kết nối ItemDatabase và ConfirmationPopup cho phép người chơi mua vật phẩm."))
    body_xml.append(p_bullet("Thiết kế bộ lọc Dropdown tổng quát (Abstraction & SRP): ", "Xây dựng DropdownHandler với phương thức Generic InitWithEnum<T> để tự động sinh danh sách lựa chọn từ Enum và quản lý sự kiện lọc vật phẩm."))
    body_xml.append(p_bullet("Đồng bộ dữ liệu vật phẩm và giao diện: ", "Chuẩn hóa ItemDatabase nạp dữ liệu từ Resources, bổ sung ItemType và Reset() trên ScriptableObject, đồng thời đồng bộ toàn bộ giao diện theo một bộ asset thống nhất."))

    # 3. Nội dung thực hiện
    body_xml.append(p("3. Nội dung thực hiện", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("3.1. Xây dựng hệ thống tiền tệ (MoneyManager & MoneyUI)", bold=True, size=26, space_after=60))
    body_xml.append(p_bullet("MoneyManager (Singleton): ", "Quản lý biến CurrentMoney với quyền ghi đóng gói (private set), phát sự kiện static OnMoneyChanged mỗi khi số dư thay đổi. Cung cấp đầy đủ các phương thức nghiệp vụ gồm AddMoney(), SpendMoney() (trả về bool kiểm tra hợp lệ), CanAfford() (phục vụ kiểm tra và đổi màu/trạng thái nút mua) và LoadMoney() (chuẩn bị cho tính năng Save/Load)."))
    body_xml.append(p_bullet("MoneyUI trên HUD: ", "Đăng ký lắng nghe MoneyManager.OnMoneyChanged trong OnEnable/OnDisable để tự động cập nhật hiển thị số tiền của người chơi lên màn hình chính."))

    body_xml.append(p("3.2. Xây dựng hệ thống Cửa hàng (ShopUI) và ItemDatabase", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Nút Cửa hàng trên ActionBarHUD: ", "Thêm nút shopB vào thanh công cụ HUD, lắng nghe sự kiện click để gọi UIManager.Instance.OpenPanel<ShopUI>(...) hiển thị giao diện mua sắm."))
    body_xml.append(p_bullet("Cơ sở dữ liệu vật phẩm ItemDatabase (Singleton): ", "Tự động nạp toàn bộ ScriptableObject kế thừa ItemData từ thư mục Resources/Items vào Dictionary khi khởi tạo, cung cấp GetAllItems() và GetItemByName() để ShopUI lấy danh sách vật phẩm cố định."))
    body_xml.append(p_bullet("Quy trình mua hàng trên ShopUI & ShopItemButtonUI: ", "Khởi tạo danh sách các nút vật phẩm một lần; tự động cập nhật trạng thái/màu chữ giá bán dựa vào MoneyManager.CanAfford(). Khi click chọn vật phẩm, hệ thống mở ConfirmationPopup xác nhận trước khi gọi SpendMoney() và InventoryManager.Instance.AddItem()."))

    body_xml.append(p("3.3. Thiết kế bộ lọc DropdownHandler theo nguyên lý Abstraction & SRP", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Chuẩn hóa Enum ItemType và Reset() trên ItemData: ", "Thêm enum ItemType vào ItemData kèm thuộc tính [Description] tiếng Việt (gồm: Tất cả, Hạt giống, Nông sản, Nguyên liệu, Gia vị). Áp dụng phương thức Reset() trong SeedData và PlantProductData để tự động gán đúng itemType mặc định khi tạo asset mới trên Editor."))
    body_xml.append(p_bullet("Xây dựng DropdownHandler.InitWithEnum<T>: ", "Thiết kế hàm Generic InitWithEnum<T>(Action<T?> onSelected, bool includeAllOption) where T : struct, Enum giúp bất kỳ TMP_Dropdown nào cũng có thể tự động nạp danh sách lựa chọn từ Enum truyền vào (thông qua EnumHelper.GetDescriptionList<T>()) và tự đăng ký sự kiện onValueChanged. Thiết kế tuân thủ nguyên lý Abstraction (tái sử dụng cho mọi Dropdown) và Single Responsibility Principle (DropdownHandler tự quản lý danh sách và sự kiện của chính nó)."))

    body_xml.append(p("3.4. Chuẩn hóa vòng đời khởi tạo và đồng bộ giao diện", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Tách hàm khởi tạo OnInit() khỏi Lifecycle mặc định: ", "Sử dụng các hàm khởi tạo chủ động như OnInit() do Manager điều phối thay vì phụ thuộc hoàn toàn vào Awake()/Start(), tránh lỗi gọi tới các Singleton Manager khi chưa kịp khởi tạo xong."))
    body_xml.append(p_bullet("Đồng bộ hóa toàn bộ UI theo 1 bộ asset duy nhất: ", "Cập nhật lại các khung nền, nút bấm và icon của HUD, ShopUI, InventoryUI và Popup về cùng một bộ tài nguyên đồ họa nhằm đảm bảo tính thẩm mỹ và nhất quán."))

    # 4. Kết quả đạt được
    body_xml.append(p("4. Kết quả đạt được", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("4.1. Bộ lọc DropdownHandler tổng quát bằng Generic & Enum", bold=True, size=26, space_after=60))
    body_xml.append(p("DropdownHandler hoạt động độc lập, tự sinh các tùy chọn 'Tất cả', 'Hạt giống', 'Nông sản'... từ ItemType và bắn callback chính xác mỗi khi người chơi thay đổi bộ lọc:"))
    body_xml.append(p_code("""// Khởi tạo Dropdown tổng quát từ Enum trong DropdownHandler.cs
public void InitWithEnum<T>(Action<T?> onSelected = null, bool includeAllOption = true) where T : struct, Enum
{
    myDropdown.ClearOptions();
    List<string> options = new List<string>();
    if (includeAllOption) options.Add("Tất cả");
    options.AddRange(EnumHelper.GetDescriptionList<T>());
    myDropdown.AddOptions(options);

    myDropdown.onValueChanged.RemoveAllListeners();
    myDropdown.onValueChanged.AddListener(index => {
        if (includeAllOption && index == 0) { onSelected?.Invoke(null); return; }
        int enumIdx = includeAllOption ? index - 1 : index;
        onSelected?.Invoke((T)Enum.GetValues(typeof(T)).GetValue(enumIdx));
    });
}"""))

    body_xml.append(p("4.2. Hệ thống nạp dữ liệu ItemDatabase và quản lý tiền tệ MoneyManager", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("ItemDatabase nạp toàn bộ vật phẩm từ Resources/Items, trong khi MoneyManager đảm bảo tính toàn vẹn số dư và thông báo tức thời tới HUD và ShopUI:"))
    body_xml.append(p_code("""// Kiểm tra khả năng chi trả và trừ tiền an toàn trong MoneyManager.cs
public bool CanAfford(int amount) => amount >= 0 && CurrentMoney >= amount;

public bool SpendMoney(int amount)
{
    if (amount < 0 || !CanAfford(amount)) return false;
    CurrentMoney -= amount;
    OnMoneyChanged?.Invoke(CurrentMoney);
    return true;
}"""))

    body_xml.append(p("4.3. Giao diện Cửa hàng (ShopUI) và lọc vật phẩm không cần Destroy/Instantiate lại", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("ShopUI chỉ khởi tạo nút một lần; khi người chơi lọc theo loại vật phẩm hoặc thay đổi số dư tiền, hệ thống chỉ ẩn/hiện GameObject hoặc cập nhật màu sắc tương ứng:"))
    body_xml.append(p_code("""// Lọc danh sách nút vật phẩm trong ShopUI.cs
private void ApplyFilter(ItemType? selectedType)
{
    bool showAll = selectedType == null;
    foreach (ShopItemButtonUI btn in spawnedButtons)
    {
        if (btn == null || btn.ItemData == null) continue;
        btn.gameObject.SetActive(showAll || btn.ItemData.itemType == selectedType);
    }
}"""))

    # 5. Minh chứng kết quả (Đề xuất chụp ảnh)
    body_xml.append(p("5. Minh chứng kết quả (Đề xuất danh mục ảnh chụp)", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p("Dưới đây là danh sách các ảnh minh chứng đề xuất chụp từ Unity Editor để chèn vào báo cáo:", space_after=60))
    body_xml.append(p_bullet("Hình 1 – Giao diện HUD đồng bộ asset mới và hiển thị tiền tệ (MoneyUI): ", "Ảnh chụp Game View cho thấy nút Cửa hàng trên ActionBarHUD cùng khung hiển thị số tiền hiện tại."))
    body_xml.append(p_bullet("Hình 2 – Giao diện Cửa hàng (ShopUI) và bộ lọc Dropdown: ", "Ảnh chụp Game View khi mở ShopUI, hiển thị danh sách vật phẩm, giá bán (có nút đổi màu đỏ khi không đủ tiền) và Dropdown mở các lựa chọn 'Tất cả', 'Hạt giống', 'Nông sản'."))
    body_xml.append(p_bullet("Hình 3 – Hộp thoại xác nhận mua hàng và cập nhật kho đồ: ", "Ảnh chụp khi bấm mua một vật phẩm (ConfirmationPopup xác nhận trừ tiền và InventoryUI nhận thêm vật phẩm vừa mua)."))
    body_xml.append(p_bullet("Hình 4 – Cấu hình ItemDatabase và MoneyManager trên Inspector: ", "Ảnh chụp Inspector/Console khi khởi chạy Scene cho thấy log 'Đã load thành công X vật phẩm' từ Resources/Items và trạng thái MoneyManager."))

    # 6. Khó khăn và hướng giải quyết
    body_xml.append(p("6. Khó khăn và hướng giải quyết", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("6.1. Các vấn đề kỹ thuật đã xử lý trong tuần", bold=True, size=26, space_after=60))
    body_xml.append(p_bullet("Xung đột thứ tự khởi tạo giữa UI và các Singleton Manager: ", "Nếu đặt logic lấy dữ liệu từ ItemDatabase hoặc MoneyManager trong Awake()/Start() mặc định, rất dễ gặp lỗi khi Manager chưa kịp khởi tạo. Giải quyết: Tách logic khởi tạo thành hàm OnInit() chủ động do UIManager/HUD điều phối gọi đúng thời điểm."))
    body_xml.append(p_bullet("Tránh lặp mã nguồn khi triển khai nhiều Dropdown lọc dữ liệu: ", "Nếu mỗi menu (ShopUI, InventoryUI, CookingUI sau này) đều viết lại code đổ option và gán listener sẽ gây dư thừa và khó bảo trì. Giải quyết: Trừu tượng hóa thành DropdownHandler với hàm InitWithEnum<T> dùng chung cho mọi Enum."))
    body_xml.append(p_bullet("Thiếu nhất quán về phong cách đồ họa giao diện: ", "Các bảng UI được dựng ở các tuần trước sử dụng nhiều nguồn sprite rời rạc. Giải quyết: Rà soát và thay thế đồng bộ toàn bộ khung panel, nút bấm theo một bộ asset duy nhất."))

    # 7. Kế hoạch tuần tiếp theo
    body_xml.append(p("7. Kế hoạch tuần tiếp theo", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p_bullet("Xây dựng chế độ Nấu ăn theo công thức (Cooking System): ", "Thiết kế ScriptableObject công thức món ăn (RecipeData), giao diện nấu ăn và cơ chế tiêu thụ nông sản/nguyên liệu từ Inventory để tạo thành phẩm."))
    body_xml.append(p_bullet("Triển khai tính năng Lưu và Nạp game (Save / Load System): ", "Lưu trữ trạng thái tiền tệ (MoneyManager.LoadMoney), kho đồ (InventoryManager.LoadInventory), thời gian và trạng thái các ô đất."))
    body_xml.append(p_bullet("Xây dựng Màn hình chính (Main Menu): ", "Thiết kế giao diện bắt đầu game với các chức năng Chơi mới, Tiếp tục (Load Game) và Cài đặt."))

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
    out_file = r"e:\Unity st\Projects\Rooftop Gard\Docs\BAO_CAO_TIEN_DO_TUAN_6.docx"
    build_docx(out_file)
