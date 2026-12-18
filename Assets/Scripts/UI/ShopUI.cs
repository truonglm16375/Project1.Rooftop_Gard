using System;
using System.Collections.Generic;
using TMPro;
using UnityEngine;

public class ShopUI : BaseUIPanel
{
    [Header("Danh sách hàng cố định trong Shop")]
    [SerializeField] private List<ItemData> shopItems = new List<ItemData>();

    [Header("UI References")]
    [SerializeField] private DropdownHandler filterDropdown;
    [SerializeField] private Transform buttonContainer;
    [SerializeField] private ShopItemButtonUI buttonPrefab;

    private readonly List<ShopItemButtonUI> spawnedButtons = new List<ShopItemButtonUI>();

    public override void OnInit()
    {
        base.OnInit();
        filterDropdown.InitWithEnum<ItemType> (ApplyFilter);
        
        shopItems.AddRange(ItemDatabase.Instance.GetAllItems());
        InitShopButtons();
    }

    protected override void OnShow()
    {
        MoneyManager.OnMoneyChanged += RefreshAffordability;

        if (MoneyManager.Instance != null)
            RefreshAffordability(MoneyManager.Instance.CurrentMoney);

        if (filterDropdown != null)
            ApplyFilter(filterDropdown.GetSelectedEnum<ItemType>());
    }

    protected override void OnHide()
    {
        MoneyManager.OnMoneyChanged -= RefreshAffordability;
    }

    private void InitShopButtons()
    {
        if (buttonContainer == null || buttonPrefab == null) return;

        foreach (Transform child in buttonContainer)
            Destroy(child.gameObject);
        spawnedButtons.Clear();

        foreach (ItemData item in shopItems)
        {
            if (item == null) continue;
            ShopItemButtonUI btn = Instantiate(buttonPrefab, buttonContainer);
            btn.Setup(item, HandleItemClicked);
            spawnedButtons.Add(btn);
        }
    }

    private void ApplyFilter(ItemType? selectedType)
    {
        bool showAll = selectedType == null;
        
        foreach (ShopItemButtonUI btn in spawnedButtons)
        {
            if (btn == null || btn.ItemData == null) continue;
            bool shouldShow = showAll || btn.ItemData.itemType == selectedType;
            btn.gameObject.SetActive(shouldShow);
        }
    }

    private void RefreshAffordability(int currentMoney)
    {
        foreach (ShopItemButtonUI btn in spawnedButtons)
        {
            btn.UpdateAffordability(currentMoney);
        }
    }

    private void HandleItemClicked(ItemData item)
    {
        if (item == null || MoneyManager.Instance == null) return;

        if (!MoneyManager.Instance.CanAfford(item.price))
        {
            Debug.Log($"Không đủ tiền để mua {item.itemName} (Cần {item.price}).");
            return;
        }

        UIManager.Instance.OpenPanel<ConfirmationPopup>(popup =>
        {
            popup.Setup(
                $"Bạn có muốn mua {item.itemName}\nvới giá {item.price:N0} G?",
                onConfirm: () => BuyItem(item)
            );
        });
    }

    private void BuyItem(ItemData item)
    {
        if (MoneyManager.Instance.SpendMoney(item.price))
        {
            InventoryManager.Instance.AddItem(item, 1);
            Debug.Log($"Đã mua thành công: {item.itemName}");
        } 
        else
        {
            Debug.Log($"Không thể mua: {item.itemName}");
        }
    }
}
