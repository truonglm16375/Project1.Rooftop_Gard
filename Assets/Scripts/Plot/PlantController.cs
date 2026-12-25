using UnityEngine;
using System;

public enum PlantState 
{
    // Cây tái sinh (canRegrow): Seed -> Sprout -> Growing -> Mature -> Harvested -> Mature...
    // Cây một vụ: Seed -> Sprout -> Growing -> Mature -> (Thu hoạch / Hủy)
    // Cây thiếu nước quá số giờ quy định: Withered (Héo úa)
    Seed,       // 0: Hạt giống
    Sprout,     // 1: Mầm non
    Growing1,    // 2: Đang lớn
    Growing2,
    Growing3,   // Cây về trạng thái này sau khi Harvest
    Mature, 
    // Withered - future development
}

public class PlantController : MonoBehaviour 
{
    [Header("Reference")]
    [SerializeField] private SpriteRenderer spriteRenderer;
    [SerializeField] private PlotController plotController;
    // Trạng thái cây
    private PlantData plantData;
    public PlantStateData currentStateData { get; private set; }
    public PlantState currentState { get; private set; }
    public int minutesDelta { get; private set; } = 0;
    public int minutesNeededForNextState { get; private set; } = 0;
    public bool isPlanted => plantData != null;
    public PlantData CurrentPlantData => plantData;

    // Bỏ qua mốc 10 phút đầu tiên ngay sau khi bắt đầu hành động (vd: gieo hạt, tưới nước)
    // để thời gian thực tế được tính từ mốc b + 10.
    private bool skipNextTick = false;

    // Event thông báo khi cây đổi trạng thái
    public static event Action<PlantState> OnPlantStateChanged;
    
    private void Awake() 
    {
        // Đảm bảo hiển thị cây nổi trên bề mặt ô đất
        SpriteRenderer parentRenderer = GetComponentInParent<SpriteRenderer>();
        if (parentRenderer != null && spriteRenderer != null)
        {
            spriteRenderer.sortingLayerID = parentRenderer.sortingLayerID;
            spriteRenderer.sortingOrder = parentRenderer.sortingOrder + 1;
        }
    }

    private void Start() 
    {

    }

    // Xử lí event
    private void OnEnable() 
    {
        GameClock.OnTenMinutesPassed += HandleTenMinutesPassed;
    }

    private void OnDisable() 
    {
        GameClock.OnTenMinutesPassed -= HandleTenMinutesPassed;
    }

    /// <summary>
    /// Đánh dấu hành động vừa xảy ra ở mốc phút b -> bắt đầu tính giờ từ mốc b + 10.
    /// </summary>
    public void DeferNextTick()
    {
        skipNextTick = true;
    }

    //===================================
    // Xử lí Event
    //===================================
    private void HandleTenMinutesPassed(int minutesPassed)
    {
        if (!isPlanted || minutesPassed <= 0) return;

        if (skipNextTick)
        {
            skipNextTick = false;
            minutesPassed -= GameClock.STEP_MINUTES;
            if (minutesPassed <= 0) return;
        }

        if (currentStateData.needWater && !plotController.isWatered) return;
        Grow(minutesPassed);
    }

    public void Grow(int minutes = GameClock.STEP_MINUTES)
    {
        if (!isPlanted) return;
        if (currentState == PlantState.Mature) return;

        minutesDelta += minutes;

        // Tăng trưởng tuần tự: Seed (0) -> Sprout (1) -> Growing 1,2,3 (2,3,4) -> Mature (5)
        while (minutesNeededForNextState > 0 && minutesDelta >= minutesNeededForNextState)
        {
            minutesDelta -= minutesNeededForNextState;
            if (currentState < PlantState.Mature) {
                ChangePlantState(currentState, 2);
            }
            else {
                minutesDelta = 0;
                break;
            }
        }
    }

    public void ChangePlantState(PlantState state, int code)
    {
        if(currentStateData.needWater) plotController.ConsumeWater();

        currentStateData = plantData.GetPlantStateData(state, code);
        currentState = currentStateData.state;
        OnPlantStateChanged?.Invoke(currentState);

        spriteRenderer.sprite = currentStateData.sprite;
        minutesNeededForNextState = currentStateData.timeNeeded;
    }

    //===================================
    //===== Xử lí Action ================
    //===================================
    public void Plant(PlantData data)
    {
        if (data == null) return;

        plantData = data;
        minutesDelta = 0;
        skipNextTick = true; // Tính thời gian bắt đầu từ mốc b + 10
        ChangePlantState(PlantState.Seed, 1);
    }
    public void Harvest()
    {
        if (currentStateData.state != PlantState.Mature) return;
        InventoryManager.Instance.AddItem(
            plantData.plantProduct, 
            UnityEngine.Random.Range(plantData.minYield, plantData.maxYield)
        );
        if (plantData.canRegrow)
        {
            minutesDelta = 0;
            skipNextTick = true; // Tái sinh từ mốc b + 10
            ChangePlantState(currentState, 0);
        }
        else
        {
            ClearPlant();
        }
    }
    public void ClearPlant()
    {
        plantData = null;
        minutesDelta = 0;
        minutesNeededForNextState = 0;
        skipNextTick = false;
        if (spriteRenderer != null)
        {
            spriteRenderer.sprite = null;
        }
        gameObject.SetActive(false);
    }
}