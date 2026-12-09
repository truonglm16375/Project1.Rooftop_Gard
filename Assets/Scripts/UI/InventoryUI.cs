using UnityEngine;
using System;
using TMPro;
using UnityEngine.UI;

public class InventoryUI : BaseUIPanel
{
    [Header("Grid")]
    [SerializeField] private Transform buttonContainer;
    [SerializeField] private InventoryButtonUI buttonPrefab;

    [Header("Detail Panel")]
    [SerializeField] private TextMeshProUGUI itemNameText;
    [SerializeField] private TextMeshProUGUI descriptionText;
    [SerializeField] private Button SellButton;

    private ItemStack currentSelected;

    private void OnEnable()
    {
        InventoryManager.OnInventoryChanged += RefreshUI;
        RefreshUI(); // Vẽ lại ngay mỗi lần mở bảng
    }

    private void OnDisable()
    {
        InventoryManager.OnInventoryChanged -= RefreshUI;
    }

    public void RefreshUI()
    {
        // Xóa các nút cũ
        foreach (Transform child in buttonContainer)
            Destroy(child.gameObject);
        
        var items = InventoryManager.Instance.GetAllItems();
        foreach (var stack in items)
        {
            var btn = Instantiate(buttonPrefab, buttonContainer);
            btn.Setup(stack, HandleItemClicked);
        }

        // Cập nhật lại vùng Mô tả 
        if (items.Count > 0)
            HandleItemClicked(items[0]);
        else
            ClearDetailPanel();
    }

    private void HandleItemClicked(ItemStack selectedStack)
    {
        currentSelected = selectedStack;
        itemNameText.text = selectedStack.itemData.itemName;
        descriptionText.text = selectedStack.itemData.description;
        // Bật/tắt nút "Sử dụng" hoặc "Bán" tùy loại vật phẩm tại đây
    }

    private void ClearDetailPanel()
    {
        currentSelected = null;
        itemNameText.text = "";
        descriptionText.text = "Túi đồ trống.";
    }
}