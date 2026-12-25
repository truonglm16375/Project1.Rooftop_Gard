using UnityEngine;
using UnityEngine.UI;
using System;

public class ActionBarHUD : MonoBehaviour
{
    [Header("Cấu hình Nấu ăn")]
    [SerializeField] private Button cookingB;
    [Header("Cấu hình Cửa hàng")]
    [SerializeField] private Button shopB;
    [Header("Cấu hình Kho đồ")]
    [SerializeField] private Button inventoryB;
    [Header("Cấu hình Tạm dừng")]
    [SerializeField] private Button pauseB;
    [Header("Cấu hình Dọn Dẹp")]
    [SerializeField] private Button donDepB;
    [SerializeField] private Sprite normalSprite, activeSprite;

    private void Awake() {
        donDepB.onClick.AddListener(() => PlotManager.Instance.ToggleClearMode());
        pauseB.onClick.AddListener(() => GameManager.Instance.TogglePause());
        inventoryB.onClick.AddListener(() => UIManager.Instance.OpenPanel<InventoryUI>());
        shopB.onClick.AddListener(() => UIManager.Instance.OpenPanel<ShopUI>());
        cookingB.onClick.AddListener(() => UIManager.Instance.OpenPanel<CookingUI>());
    }

    private void OnEnable()
    {
        PlotManager.Instance.OnClearModeChange += UpdateClearButtonVisual;
    }

    private void OnDisable()
    {
        if (PlotManager.Instance != null)
            PlotManager.Instance.OnClearModeChange -= UpdateClearButtonVisual;
    }
    
    private void UpdateClearButtonVisual(bool isActive)
    {
        Debug.Log($"Update visual {isActive}");
        donDepB.image.sprite = isActive ? activeSprite : normalSprite;
    }  
}