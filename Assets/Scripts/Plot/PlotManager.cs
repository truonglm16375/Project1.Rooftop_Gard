using UnityEngine;
using UnityEngine.UI;
public class PlotManager : MonoBehaviour
{
    public static PlotManager Instance {get ; private set;}
    private PlotController selectedPlot;
    
    [Header("Cấu hình Dọn Dẹp")]
    public bool isClearMode = false;
    [SerializeField] private Button donDepB;
    [SerializeField] private Sprite normalSprite, activeSprite;
    [SerializeField] public ConfirmationPopup donDepConfirmation;

    private void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }
        Instance = this;
    }

    private void OnEnable()
    {
        if (donDepB != null) donDepB.onClick.AddListener(OnDonDepB);
    }

    private void OnDisable()
    {
        if (donDepB != null) donDepB.onClick.RemoveListener(OnDonDepB);
    }

    public void OnDonDepB()
    {
        if (selectedPlot != null) selectedPlot.DisableActionMenu();
        isClearMode = !isClearMode;
        donDepB.image.sprite = isClearMode ? activeSprite : normalSprite;
    }   
    
    public void SelectPlot(PlotController plot)
    {
        selectedPlot = plot;
        selectedPlot.DisableActionMenu();
    }

    // GieoHat cần qua trung gian SeedMenu nên yêu cầu PlotManager quản lý SelectedPlot
    // ThuHoach gọi trực tiếp PlotController
    public void GieoHat(SeedData data)
    {
        selectedPlot.GieoHat(data);
        selectedPlot = null; 
    }

}
