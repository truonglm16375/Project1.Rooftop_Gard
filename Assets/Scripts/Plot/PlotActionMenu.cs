using UnityEngine;
using UnityEngine.UI;
using UnityEngine.Serialization;

public class PlotActionMenu : MonoBehaviour 
{
    [Header("Tham chiếu cốt lõi")]
    [SerializeField] private PlotController plotController;

    [Header("Các nút chức năng")]
    [SerializeField] private Button gieoHatB;
    [SerializeField] private Button tuoiNuocB;
    [SerializeField] private Button thuHoachB;

    [Header("Tùy chọn hiển thị")]
    [Tooltip("Nếu true, nút không thỏa mãn sẽ bị ẩn (SetActive false). Nếu false, nút chỉ bị mờ/vô hiệu hóa click (interactable = false)")]
    [SerializeField] private bool hideDisabledButtons = true;


    private void Awake()
    {
        if (plotController == null)
        {
            plotController = GetComponentInParent<PlotController>();
        }
    }

    private void OnEnable()
    {
        if (plotController == null)
        {
            plotController = GetComponentInParent<PlotController>();
        }

        // Đăng ký sự kiện các nút
        if (gieoHatB != null) gieoHatB.onClick.AddListener(plotController.OnGieoHatButton);
        if (tuoiNuocB != null) tuoiNuocB.onClick.AddListener(plotController.OnTuoiNuocButton);
        if (thuHoachB != null) thuHoachB.onClick.AddListener(plotController.OnThuHoachButton);

        // Lắng nghe khi cây đổi trạng thái để cập nhật nút tức thời
        PlantController.OnPlantStateChanged += HandlePlantStateChanged;

        // Cập nhật trạng thái bật/tắt (interactable) cho toàn bộ các nút
        UpdateButtonStates();
    }

    private void OnDisable() 
    {
        // Hủy đăng ký các nút
        if (gieoHatB != null) gieoHatB.onClick.RemoveListener(plotController.OnGieoHatButton);
        if (tuoiNuocB != null) tuoiNuocB.onClick.RemoveListener(plotController.OnTuoiNuocButton);
        if (thuHoachB != null) thuHoachB.onClick.RemoveListener(plotController.OnThuHoachButton);

        PlantController.OnPlantStateChanged -= HandlePlantStateChanged;
    }

    private void HandlePlantStateChanged(PlantState newState)
    {
        UpdateButtonStates();
    }

    // ==========================================
    // QUẢN LÝ TRẠNG THÁI BUTTON (INTERACTABLE)
    // ==========================================
    public void UpdateButtonStates()
    {
        if (plotController != null) {
            SetButtonState(gieoHatB, plotController.CanPlant());
            SetButtonState(tuoiNuocB, plotController.CanWater());
            SetButtonState(thuHoachB, plotController.CanHarvest());
        }
    }
    // Ẩn các nút, không cần check khả thi khi ấn 
    private void SetButtonState(Button btn, bool isAllowed)
    {
        if (btn == null) return;
        if (hideDisabledButtons) btn.gameObject.SetActive(isAllowed);
        else btn.interactable = isAllowed;
    }
}
