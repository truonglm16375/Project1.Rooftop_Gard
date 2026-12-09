import os
import zipfile

def build_docx(output_path):
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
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
    body_xml.append(p("BÁO CÁO TIẾN ĐỘ TUẦN 4", bold=True, size=36, align="center", color="C00000", space_after=200))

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
    body_xml.append(p_bullet("Hoàn thiện luồng dọn dẹp ô đất (ClearMode): ", "Quản lý trạng thái dọn dẹp tập trung thông qua PlotManager, kết hợp hộp thoại xác nhận (ConfirmationPopup) trước khi xóa cây."))
    body_xml.append(p_bullet("Triển khai logic tưới nước và điều kiện sinh trưởng: ", "Bổ sung trạng thái ẩm của đất (isWatered) và ràng buộc nhu cầu nước (needWater) theo từng giai đoạn phát triển của cây."))
    body_xml.append(p_bullet("Tái cấu trúc kiến trúc UI và tách bạch logic: ", "Đưa các hàm kiểm tra điều kiện và xử lý thao tác về PlotController; sử dụng Action callback để giao tiếp một chiều giữa UI và gameplay."))
    body_xml.append(p_bullet("Hoàn thiện hiển thị ô đất và trạng thái tạm dừng (Pause): ", "Chuẩn hóa sprite ô đất (PPU, Pivot) trên Scene và đồng bộ GameClock theo GameState (Playing / Paused)."))

    # 3. Nội dung thực hiện
    body_xml.append(p("3. Nội dung thực hiện", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("3.1. Hoàn thiện luồng dọn dẹp ô đất (ClearMode) và ConfirmationPopup", bold=True, size=26, space_after=60))
    body_xml.append(p_bullet("Điều phối tập trung trong PlotManager: ", "Triển khai hàm ToggleClearMode() giúp tự động đóng menu ô đất đang mở và phát sự kiện OnClearModeChange để cập nhật giao diện nút bấm trên thanh HUD (ActionBarHUD)."))
    body_xml.append(p_bullet("Xác nhận trước khi xóa cây: ", "Khi người chơi nhấp vào ô đất trong trạng thái ClearMode, PlotController gọi UIManager.Instance.ShowConfirmation(...) hiển thị ConfirmationPopup dùng chung. Nếu xác nhận, hệ thống thực thi DonDep() để xóa cây và đặt lại trạng thái ô đất."))

    body_xml.append(p("3.2. Logic tưới nước và sinh trưởng phụ thuộc độ ẩm", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Trạng thái nước trên ô đất: ", "Bổ sung biến isWatered và hàm OnTuoiNuocButton() trong PlotController để ghi nhận thao tác tưới nước của người chơi."))
    body_xml.append(p_bullet("Kiểm soát sinh trưởng theo giai đoạn: ", "Thêm trường needWater vào struct PlantStateData (PlantData.cs). Trong PlantController.HandleHourPassed(), hệ thống chặn gọi Grow() nếu giai đoạn hiện tại yêu cầu nước nhưng ô đất chưa được tưới (currentStateData.needWater && !plotController.isWatered)."))
    body_xml.append(p_bullet("Tiêu thụ nước và tối ưu truy xuất dữ liệu: ", "Lưu trữ trực tiếp biến currentStateData trong PlantController mỗi khi gọi ChangePlantState() nhằm tránh duyệt mảng stateData lặp lại; đồng thời tự động gọi plotController.ConsumeWater() để đặt lại độ ẩm khi chuyển sang giai đoạn cần nước."))

    body_xml.append(p("3.3. Tái cấu trúc kiến trúc UI và điều phối hệ thống", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Tách bạch logic khỏi giao diện: ", "Chuyển các hàm kiểm tra điều kiện (CanPlant(), CanWater(), CanHarvest()) và xử lý sự kiện onClick từ PlotActionMenu sang PlotController."))
    body_xml.append(p_bullet("Thanh công cụ chính và trạng thái game: ", "Triển khai ActionBarHUD để quản lý tập trung các nút chức năng trên màn hình chính (Dọn dẹp, Tạm dừng) và tách enum GameState ra file riêng để các hệ thống dễ dàng tham chiếu."))
    body_xml.append(p_bullet("Giao tiếp một chiều qua Action callback: ", "Xây dựng ConfirmationPopup và chuẩn hóa luồng chọn hạt giống (SeedMenuUI.Setup(Action<SeedData>)) nhận callback trực tiếp từ PlotController. Tối ưu PlotManager bằng cách chỉ lưu tham chiếu tới ô đất đang chọn (selectedPlot) thay vì duyệt toàn bộ danh sách ô đất."))

    body_xml.append(p("3.4. Chuẩn hóa hiển thị ô đất và hệ thống thời gian", bold=True, size=26, space_before=100, space_after=60))
    body_xml.append(p_bullet("Căn chỉnh Sprite ô đất: ", "Thay thế sprite mới cho ô đất và điều chỉnh lại thông số Pixels Per Unit (PPU) cùng điểm neo Pivot trong Sprite Editor để khớp với hệ lưới Isometric."))
    body_xml.append(p_bullet("Đồng bộ tạm dừng trên GameClock: ", "Kết nối GameManager.OnGameStateChanged với GameClock để tự động dừng/tiếp tục bộ đếm thời gian khi chuyển đổi giữa GameState.Playing và GameState.Paused."))

    # 4. Kết quả đạt được
    body_xml.append(p("4. Kết quả đạt được", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("4.1. Tập trung hóa logic kiểm tra điều kiện và luồng Gieo hạt / Dọn dẹp", bold=True, size=26, space_after=60))
    body_xml.append(p("PlotController đã đảm nhận trọn vẹn việc kiểm tra trạng thái hợp lệ và xử lý hành động thông qua callback truyền vào UIManager:"))
    body_xml.append(p_code("""// Xử lý chọn hạt giống qua Action callback trong PlotController.cs
public void OnGieoHatButton()
{
    UIManager.Instance.OpenSeedMenu((selectedSeed) =>
    {
        if (selectedSeed == null) return;
        if (Inventory.Instance.SubstractItem(selectedSeed, 1))
        {
            if (!plant.activeSelf) plant.SetActive(true);
            plantController.Plant(selectedSeed.plantData);
        }
    });
    DisableActionMenu();
}"""))

    body_xml.append(p("4.2. Cơ chế tưới nước và cache trạng thái cây trồng", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("PlantController kiểm soát chính xác điều kiện tưới nước trước khi tăng trưởng và lưu cache currentStateData giúp truy xuất tức thời:"))
    body_xml.append(p_code("""// Kiểm tra tưới nước và cập nhật cache trạng thái trong PlantController.cs
private void HandleHourPassed(int hoursPassed)
{
    if (!isPlanted) return;
    if (currentStateData.needWater && !plotController.isWatered) return;
    Grow(hoursPassed);
}

public void ChangePlantState(PlantState newState)
{
    if (currentStateData.needWater) plotController.ConsumeWater();
    currentStateData = plantData.GetPlantStateData(newState);
    currentState = currentStateData.state;
    OnPlantStateChanged?.Invoke(currentState);
    spriteRenderer.sprite = currentStateData.sprite;
    hoursNeededForNextState = currentStateData.timeNeeded;
}"""))

    body_xml.append(p("4.3. Hộp thoại xác nhận dùng chung và xử lý hủy khi bấm Blocker", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p("ConfirmationPopup cho phép tái sử dụng linh hoạt cho nhiều hành động xác nhận khác nhau và đảm bảo kích hoạt callback hủy khi đóng bằng nút Cancel hoặc vùng nền mờ Blocker:"))
    body_xml.append(p_code("""// Thiết lập popup xác nhận với callback trong ConfirmationPopup.cs
public void Setup(string message, Action onConfirm, Action onCancel)
{
    messageText.text = message;
    confirmButton.onClick.RemoveAllListeners();
    confirmButton.onClick.AddListener(() => {
        UIManager.Instance.CloseTopPanel();
        onConfirm?.Invoke();
    });
    cancelButton.onClick.RemoveAllListeners();
    cancelButton.onClick.AddListener(() => {
        UIManager.Instance.CloseTopPanel();
        onCancel?.Invoke();
    });
}"""))

    # 5. Minh chứng kết quả (Đề xuất chụp ảnh)
    body_xml.append(p("5. Minh chứng kết quả (Đề xuất danh mục ảnh chụp)", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p("Dưới đây là danh sách các ảnh minh chứng đề xuất chụp trực tiếp từ Unity Editor để bổ sung vào mục này:"))
    body_xml.append(p_bullet("Hình 1 – Giao diện thanh HUD và chế độ Dọn dẹp (ClearMode): ", "Ảnh chụp màn hình Game View thể hiện nút Dọn dẹp trên ActionBarHUD chuyển sang trạng thái kích hoạt (activeSprite) khi bật ClearMode."))
    body_xml.append(p_bullet("Hình 2 – Hộp thoại xác nhận (ConfirmationPopup): ", "Ảnh chụp Game View khi nhấp vào ô đất có cây ở chế độ ClearMode, hiển thị popup 'Xác nhận xóa cây? (Không hoàn trả hạt giống)' cùng lớp Blocker phía sau."))
    body_xml.append(p_bullet("Hình 3 – Cấu hình thuộc tính needWater trong PlantData: ", "Ảnh chụp Inspector của một PlantData mẫu thể hiện các giai đoạn sinh trưởng đã bổ sung tùy chọn Need Water."))
    body_xml.append(p_bullet("Hình 4 – Hiển thị sprite ô đất và cây trồng sau khi căn chỉnh PPU/Pivot: ", "Ảnh chụp Scene/Game View cho thấy sprite ô đất mới và sprite cây trồng khớp tâm lưới Isometric, không còn bị lệch hoặc sai tỉ lệ."))
    body_xml.append(p_bullet("Hình 5 – Kiểm thử trạng thái Tưới nước và Pause: ", "Ảnh chụp Inspector của PlotController thể hiện biến isWatered thay đổi khi bấm nút Tưới nước, và trạng thái GameManager chuyển sang Paused khi bấm nút Tạm dừng."))

    # 6. Khó khăn và hướng giải quyết
    body_xml.append(p("6. Khó khăn và hướng giải quyết", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))

    body_xml.append(p("6.1. Các vấn đề kỹ thuật đã xử lý trong tuần", bold=True, size=26, space_after=60))
    body_xml.append(p_bullet("Phụ thuộc chéo giữa UI và Logic gameplay: ", "Ban đầu các hàm kiểm tra điều kiện và xử lý nút bấm đặt tại ActionMenu hoặc gắn trực tiếp vào từng PlantController, dễ gây lỗi gọi nhầm giữa các ô đất và khó bảo trì. Giải quyết: Gom toàn bộ logic điều kiện về PlotController và dùng Action callback truyền dữ liệu một chiều giữa UI (SeedMenuUI, ConfirmationPopup) với gameplay."))
    body_xml.append(p_bullet("Sai lệch kích thước và vị trí hiển thị của sprite đất: ", "Sprite ô đất mới khi đưa vào Scene bị lệch tâm và không khớp tỉ lệ với hệ thống lưới. Giải quyết: Tinh chỉnh lại thông số Pixels Per Unit (PPU) và điểm neo Pivot trong Sprite Editor để đồng bộ với tọa độ của ô đất."))
    body_xml.append(p_bullet("Bỏ sót logic hủy khi đóng Popup bằng vùng nền mờ (Blocker): ", "Khi bấm ra ngoài ConfirmationPopup, hệ thống chỉ đóng giao diện mà không kích hoạt hành động hủy đi kèm. Giải quyết: Bổ sung phương thức virtual onCancel() trên lớp cha BaseUIPanel để UIManager gọi trước khi CloseTopPanel() khi nhấn vào Blocker, cho phép lớp con override khi cần."))
    body_xml.append(p_bullet("Truy xuất dữ liệu trạng thái cây lặp lại nhiều lần: ", "PlantController phải duyệt mảng stateData mỗi khi cần kiểm tra thông tin trạng thái hiện tại. Giải quyết: Lưu cache trực tiếp currentStateData ngay trong hàm ChangePlantState()."))

    body_xml.append(p("6.2. Các vấn đề chưa giải quyết", bold=True, size=26, space_before=80, space_after=60))
    body_xml.append(p_bullet("Chưa có phản hồi hình ảnh (Visual Feedback) cho trạng thái tưới nước: ", "Hệ thống mới xử lý xong biến logic isWatered, chưa có hiệu ứng lúc tưới và chưa cập nhật sprite/màu sắc để phân biệt trực quan giữa đất khô và đất đã tưới ướt."))
    body_xml.append(p_bullet("Chưa chặn tương tác người chơi khi tạm dừng (Pause): ", "Chức năng Pause hiện tại mới dừng bộ đếm thời gian của GameClock, chưa khóa thao tác click chuột lên ô đất, trồng cây hay mở menu khi game đang ở trạng thái GameState.Paused."))

    # 7. Kế hoạch tuần tiếp theo
    body_xml.append(p("7. Kế hoạch tuần tiếp theo", bold=True, size=28, space_before=160, space_after=80, color="1F4E79"))
    body_xml.append(p_bullet("Hoàn thiện phản hồi hình ảnh khi tưới nước: ", "Cập nhật sprite hoặc màu sắc cho ô đất dựa trên biến isWatered và bổ sung hiệu ứng trực quan khi người chơi thực hiện tưới nước."))
    body_xml.append(p_bullet("Khóa tương tác gameplay khi tạm dừng (Pause): ", "Kiểm tra GameManager.Instance.currentState == GameState.Paused tại các điểm nhận input (PlotController, CameraController, HUD) để chặn thao tác trên sân vườn khi đang tạm dừng."))
    body_xml.append(p_bullet("Phát triển giao diện Kho đồ (Inventory UI): ", "Xây dựng bảng hiển thị trực quan số lượng hạt giống và nông sản người chơi đang sở hữu."))
    body_xml.append(p_bullet("Mở rộng cơ chế héo úa (Withered) và hệ thống nấu ăn cơ bản: ", "Bổ sung đếm thời gian thiếu nước dẫn đến héo cây và thiết kế dữ liệu công thức chế biến món ăn từ nông sản thu hoạch."))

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
    out_file = r"e:\Unity st\Projects\Rooftop Gard\Docs\BAO_CAO_TIEN_DO_TUAN_4.docx"
    build_docx(out_file)
