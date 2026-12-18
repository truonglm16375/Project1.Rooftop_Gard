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
    body_xml.append(p("BÁO CÁO TIẾN ĐỘ TUẦN 5", bold=True, size=36, align="center", color="C00000", space_after=200))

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
    body_xml.append(p_bullet("Tái cấu trúc hệ thống Kho đồ (Inventory & InventoryManager): ", "Tách lớp dữ liệu Inventory thành C# thuần để sẵn sàng cho tính năng Save/Load, kết hợp InventoryManager làm lớp bọc trung gian quản lý sự kiện và quyền truy cập dữ liệu."))
    body_xml.append(p_bullet("Hoàn thiện giao diện Kho đồ (InventoryUI): ", "Xây dựng bảng hiển thị danh sách vật phẩm, tự động cập nhật theo sự kiện và hiển thị thông tin chi tiết khi chọn."))
    body_xml.append(p_bullet("Nâng cấp UIManager và chuẩn hóa vòng đời khởi tạo UI: ", "Bổ sung tra cứu panel theo kiểu (Dictionary<Type, BaseUIPanel>), hỗ trợ truyền setup qua OpenPanel<T>, phân biệt Popup (IsPopup) và khắc phục triệt để lỗi NullReferenceException khi khởi tạo."))
    body_xml.append(p_bullet("Chuyển đổi góc nhìn và nâng cấp tài nguyên đồ họa (Assets): ", "Chuyển màn chơi từ Isometric sang Top-down cho đồng bộ với bộ tài nguyên mới, vẽ lại hệ thống Tilemap và thiết kế giao diện cuộn (ScrollView) cho SeedMenuUI và InventoryUI."))

    # 3. Nội dung thực hiện
    body_xml.append(p("3. Nội dung thực hiện", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("3.1. Kiến trúc Inventory – InventoryManager và Giao diện InventoryUI", bold=True, size=26, space_after=60))
    body_xml.append(p_bullet("Tách Inventory thành C# thuần ([Serializable]): ", "Loại bỏ kế thừa MonoBehaviour ở Inventory để dễ dàng tuần tự hóa (serialize) phục vụ lưu/nạp dữ liệu game (Save/Load). Bảo vệ danh sách vật phẩm bằng cách đóng gói List<ItemStack> slots ở chế độ private và chỉ cung cấp IReadOnlyList<ItemStack> Slots ra bên ngoài."))
    body_xml.append(p_bullet("Xây dựng InventoryManager (Singleton): ", "Giữ tham chiếu private tới đối tượng Inventory và cung cấp các hàm bọc (GetAllItems, GetItemsByType<T>, AddItem, SubtractItem) nhằm đảm bảo mọi thay đổi dữ liệu đều đi qua Manager. Chuyển tiếp (forward) sự kiện OnInventoryChanged từ Inventory sang các script bên ngoài."))
    body_xml.append(p_bullet("Hỗ trợ LoadInventory(Inventory): ", "Hủy đăng ký sự kiện ở Inventory cũ và gắn lại callback cho Inventory mới được nạp, đồng thời phát tín hiệu cập nhật toàn bộ UI liên quan."))
    body_xml.append(p_bullet("Hoàn thiện InventoryUI và InventoryButtonUI: ", "InventoryUI đăng ký lắng nghe InventoryManager.OnInventoryChanged để gọi RefreshUI(), xóa các nút cũ và khởi tạo (Instantiate) lại danh sách nút vật phẩm. Khi nhấn vào InventoryButtonUI, callback HandleItemClicked() của InventoryUI được kích hoạt để hiển thị tên và mô tả vật phẩm lên vùng chi tiết."))

    body_xml.append(p("3.2. Nâng cấp UIManager và BaseUIPanel", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Tra cứu Panel bằng Dictionary<Type, BaseUIPanel>: ", "Trong UIManager.Awake(), hệ thống dùng GetComponentsInChildren<BaseUIPanel>(true) để tự động thu thập toàn bộ panel con vào panelLookup, phục vụ việc tìm và mở nhanh bất kỳ bảng nào qua kiểu dữ liệu."))
    body_xml.append(p_bullet("Mở rộng OpenPanel<T>(Action<T> onSetup = null): ", "Cho phép truyền biểu thức thiết lập dữ liệu (ví dụ: panel => panel.Setup(...)) ngay trước khi đưa panel vào ngăn xếp và hiển thị."))
    body_xml.append(p_bullet("Phân tách chế độ Popup trên BaseUIPanel: ", "Bổ sung thuộc tính IsPopup; khi mở một panel mới, UIManager kiểm tra !panel.IsPopup để quyết định có ẩn panel nằm ngay bên dưới trong panelStack hay giữ nguyên hiển thị nền."))

    body_xml.append(p("3.3. Chuyển đổi góc nhìn Top-down, nâng cấp Asset và ScrollView", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Chuyển góc nhìn từ Isometric sang Top-down: ", "Do giới hạn về sự đồng bộ của các gói asset tìm được, dự án chuyển sang góc nhìn Top-down, vẽ lại toàn bộ Tilemap và phân chia thành nhiều lớp Tilemap với thông số Order in Layer chuẩn xác."))
    body_xml.append(p_bullet("Cập nhật bộ Sprite mới: ", "Thay mới sprite cho ô đất (Plot), cây trồng (bao gồm cả sprite hạt giống và bộ icon trạng thái như chín / cần tưới nước để tích hợp ở bước sau), cùng giao diện SeedMenuUI và InventoryUI."))
    body_xml.append(p_bullet("Ứng dụng ScrollView cho SeedMenuUI và InventoryUI: ", "Thiết kế danh sách vật phẩm/hạt giống có thể cuộn mượt mà thông qua thành phần ScrollRect (theo dõi thao tác lăn chuột), Viewport (quản lý vùng hiển thị) và Mask (che khuất phần nội dung tràn ra ngoài khung)."))

    # 4. Kết quả đạt được
    body_xml.append(p("4. Kết quả đạt được", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("4.1. Khởi tạo UI an toàn và Lazy Initialization cho CanvasGroup", bold=True, size=26, space_after=60))
    body_xml.append(p("Hệ thống UI khởi tạo ổn định, không còn phụ thuộc vào thứ tự Awake() mặc định của Unity hay trạng thái bật/tắt của GameObject trên Editor:"))
    body_xml.append(p_code("""// Lazy Initialization cho CanvasGroup trong BaseUIPanel.cs
[RequireComponent(typeof(CanvasGroup))]
public abstract class BaseUIPanel : MonoBehaviour
{
    private CanvasGroup _canvasGroup;
    protected CanvasGroup CanvasGroup
    {
        get
        {
            if (_canvasGroup == null) TryGetComponent<CanvasGroup>(out _canvasGroup);
            return _canvasGroup;
        }
    }
}"""))

    body_xml.append(p("4.2. Quy trình khởi tạo 2 bước và mở Panel theo Generic Type", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("UIManager chủ động bật Canvas cha, đăng ký panelLookup, gọi OnInit() và Hide() kèm try-catch khoanh vùng lỗi, đồng thời hỗ trợ OpenPanel<T> linh hoạt:"))
    body_xml.append(p_code("""// Mở Panel theo kiểu Generic và kiểm tra IsPopup trong UIManager.cs
public void OpenPanel<T>(Action<T> onSetup = null) where T : BaseUIPanel
{
    if (!panelLookup.TryGetValue(typeof(T), out BaseUIPanel panel)) return;
    if (panel.IsOpen) return;

    if (!panel.IsPopup && panelStack.Count > 0)
        panelStack.Pop().Hide();

    onSetup?.Invoke((T)panel);
    PushAndShow(panel);
}"""))

    body_xml.append(p("4.3. Kiến trúc Inventory tách lớp và cập nhật InventoryUI theo sự kiện", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("InventoryManager đóng gói hoàn toàn dữ liệu kho đồ, hỗ trợ nạp lại dữ liệu (LoadInventory) và chuyển tiếp sự kiện tới InventoryUI:"))
    body_xml.append(p_code("""// Forward sự kiện và hỗ trợ LoadInventory trong InventoryManager.cs
public void LoadInventory(Inventory loadedInventory)
{
    if (_playerInventory != null)
        _playerInventory.OnInventoryChanged -= HandleInventoryChanged;

    _playerInventory = loadedInventory ?? new Inventory();
    BindInventoryEvents(_playerInventory);
    OnInventoryChanged?.Invoke();
}"""))

    # 5. Minh chứng kết quả (Đề xuất chụp ảnh)
    body_xml.append(p("5. Minh chứng kết quả (Đề xuất danh mục ảnh chụp)", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p("Dưới đây là danh sách các ảnh minh chứng đề xuất chụp từ Unity Editor để bổ sung vào báo cáo:", space_after=60))
    body_xml.append(p_bullet("Hình 1 – Toàn cảnh bản đồ Top-down mới: ", "Ảnh chụp Scene View hoặc Game View thể hiện sân thượng sau khi chuyển sang góc nhìn Top-down, phân lớp Tilemap và bộ sprite ô đất/cây trồng mới."))
    body_xml.append(p_bullet("Hình 2 – Giao diện Kho đồ (InventoryUI) với ScrollView: ", "Ảnh chụp Game View khi mở InventoryUI, hiển thị danh sách vật phẩm trong Viewport có thanh cuộn và vùng hiển thị tên/mô tả chi tiết khi click chọn."))
    body_xml.append(p_bullet("Hình 3 – Giao diện SeedMenuUI nâng cấp: ", "Ảnh chụp Game View khi mở menu chọn hạt giống với bộ sprite mới và cấu trúc ScrollView (Mask, Viewport, ScrollRect)."))
    body_xml.append(p_bullet("Hình 4 – Cấu trúc Hierarchy của UIManager và các Panel con: ", "Ảnh chụp Hierarchy cho thấy các Canvas cha ở trạng thái Active và các BaseUIPanel con được quản lý tập trung dưới UIManager."))
    body_xml.append(p_bullet("Hình 5 – Inspector của InventoryManager: ", "Ảnh chụp Inspector trong Play Mode thể hiện dữ liệu _playerInventory (slots) và tính năng ContextMenu thêm hạt giống kiểm thử."))

    # 6. Khó khăn và hướng giải quyết
    body_xml.append(p("6. Khó khăn và hướng giải quyết", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("6.1. Lỗi NullReferenceException trong quá trình khởi tạo UIManager.Awake()", bold=True, size=26, space_after=60))
    body_xml.append(p_bullet("Hiện tượng: ", "Trong UIManager.Awake(), hệ thống quét toàn bộ BaseUIPanel con để lưu vào Dictionary và gọi panel.Hide() nhằm ẩn giao diện ban đầu, nhưng phát sinh ngoại lệ NullReferenceException bên trong Hide()."))
    body_xml.append(p_bullet("Nguyên nhân gốc rễ: ", "(1) Sự bất định về thứ tự thực thi Awake() của Unity khiến UIManager.Awake() chạy trước BaseUIPanel.Awake(), làm biến canvasGroup chưa kịp gán qua TryGetComponent nên bị null. (2) Các GameObject panel hoặc Canvas cha đang tắt (activeInHierarchy == false) lúc khởi chạy Scene khiến Awake() của panel không được kích hoạt."))
    body_xml.append(p_bullet("Quy trình khắc phục: ", "Bước 1 – Dùng try-catch kèm Debug.LogError(..., panel) trong vòng lặp khởi tạo để khoanh vùng chính xác GameObject lỗi qua Hierarchy highlight và StackTrace. Bước 2 – Áp dụng Lazy Initialization cho property CanvasGroup kết hợp [RequireComponent(typeof(CanvasGroup))] để tự động gọi TryGetComponent ngay lần truy cập đầu tiên. Bước 3 – Chuẩn hóa vòng đời khởi tạo UI thành 2 bước: bật Canvas cha và đăng ký toàn bộ panel qua GetComponentsInChildren<BaseUIPanel>(true) vào Dictionary, sau đó chủ động gọi OnInit() và Hide(), giữ các nhóm Canvas ở trạng thái Active để tránh rebuild Mesh/Layout và tránh nháy UI ở frame đầu."))

    body_xml.append(p("6.2. Khó khăn về đồng bộ tài nguyên đồ họa và bảo vệ dữ liệu kho đồ", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p_bullet("Giới hạn tài nguyên góc nhìn Isometric: ", "Các gói asset cây trồng và giao diện tìm được không đồng nhất với phối cảnh Isometric ban đầu. Giải quyết: Chuyển toàn bộ màn chơi sang góc nhìn Top-down, dựng lại các lớp Tilemap và đồng bộ bộ sprite mới cho ô đất, cây và UI."))
    body_xml.append(p_bullet("Nguy cơ thay đổi dữ liệu Inventory trái phép ngoài luồng: ", "Nếu để public List<ItemStack>, các script khác có thể tự ý sửa danh sách mà không kích hoạt sự kiện cập nhật UI. Giải quyết: Đóng gói slots thành private, chỉ xuất IReadOnlyList<ItemStack> và buộc mọi thao tác thêm/trừ đi qua InventoryManager."))

    # 7. Kế hoạch tuần tiếp theo
    body_xml.append(p("7. Kế hoạch tuần tiếp theo", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p_bullet("Xây dựng hệ thống tiền tệ và cơ chế mua bán: ", "Thiết kế quản lý tiền của người chơi, liên kết thao tác bán nông sản từ InventoryUI và mua hạt giống."))
    body_xml.append(p_bullet("Thiết kế và lập trình giao diện Cửa hàng (Shop UI): ", "Áp dụng BaseUIPanel và ScrollView để hiển thị danh sách hạt giống/vật phẩm bày bán, kết nối với InventoryManager."))
    body_xml.append(p_bullet("Triển khai UI thông báo trạng thái cây trong World Space Canvas: ", "Tích hợp bộ icon trạng thái cây (đã chín có thể thu hoạch, cây đang cần tưới nước) hiển thị trực tiếp phía trên từng ô đất."))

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
    out_file = r"e:\Unity st\Projects\Rooftop Gard\Docs\BAO_CAO_TIEN_DO_TUAN_5.docx"
    build_docx(out_file)
