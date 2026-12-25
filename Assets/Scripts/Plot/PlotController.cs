using System;
using UnityEngine;
using UnityEngine.EventSystems;

public class PlotController : MonoBehaviour, IPointerClickHandler
{
    [Header("UI Reference")]
    [SerializeField] private GameObject actionMenu; 

    [Header("Plant Settings")]
    [SerializeField] public GameObject plant; // Object đại diện cho Plant
    [SerializeField] private PlantController plantController;

    // Trạng thái ô đất và cây trồng
    public bool isPlanted => plantController != null && plantController.isPlanted;
    public PlantData plantedPlant => plantController != null ? plantController.CurrentPlantData : null;
    public PlantState currentState => plantController != null ? plantController.currentState : PlantState.Seed;
    public bool isWatered = false;
    private void Awake()
    {

    }

    private void Start() 
    {
        if (actionMenu != null) actionMenu.SetActive(false);
        if (plant != null) plantController = plant.GetComponent<PlantController>();
    }

    // =============================================
    // ====== Hiển thị / Đóng Menu tương tác =======
    // =============================================
    public void OnPointerClick(PointerEventData eventData) 
    {
        if (PlotManager.Instance.isClearMode)
        {
            UIManager.Instance.OpenPanel<ConfirmationPopup> ( 
                confirmationPopup => confirmationPopup.Setup (
                    "Xác nhận xóa cây? \n(Không hoàn trả hạt giống)",
                    () => DonDep() 
                )    
            );
            PlotManager.Instance.ToggleClearMode(); // Return to normal state
            return;
        }
        // Ghi nhận ô đất này là ô đất đang được người chơi chọn
        if (PlotManager.Instance != null) 
            PlotManager.Instance.SelectPlot(this);
        if (actionMenu != null && !actionMenu.activeSelf) 
            actionMenu.SetActive(true);
    }

    public void DisableActionMenu()
    {
        if (actionMenu != null) 
            actionMenu.SetActive(false);
        if (PlotManager.Instance != null) 
            PlotManager.Instance.selectedPlot = null;
    }

    // ==========================================
    // CÁC HÀM KIỂM TRA ĐIỀU KIỆN (VALIDATION)
    // ==========================================
    public bool CanPlant()
    {
        return !isPlanted;
    }
    public bool CanWater()
    {
        return isPlanted && currentState != PlantState.Mature;
    }
    public bool CanHarvest()
    {
        return isPlanted && currentState == PlantState.Mature;
    }

    // ==========================================
    // ===== Xử lý sự kiện nút Action Menu ======
    // ==========================================
    public void OnGieoHatButton()
    {
        UIManager.Instance.OpenPanel<SeedMenuUI>( 
            seedMenu => seedMenu.Setup(OnSeedSelected));
        DisableActionMenu();
    }
    public void OnThuHoachButton()
    {
        plantController.Harvest();
        DisableActionMenu();
    }
    public void OnTuoiNuocButton()
    {
        if (!isWatered && plantController != null)
        {
            plantController.DeferNextTick(); // Tính giờ từ mốc b + 10
        }
        isWatered = true;
        DisableActionMenu();
    }
    public void DonDep()
    {
        plantController.ClearPlant();
        DisableActionMenu();
    }

    // =======  =========
    private void OnSeedSelected(SeedData selectedSeed) {
        if (selectedSeed == null) return;
        if (InventoryManager.Instance.SubtractItem(selectedSeed, 1))
        {
            if (!plant.activeSelf) plant.SetActive(true);
            plantController.Plant(selectedSeed.plantData);
        }
    }
    public void ConsumeWater()
    {
        isWatered = false;
    }
}
