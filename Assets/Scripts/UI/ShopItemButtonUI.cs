using System;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class ShopItemButtonUI : MonoBehaviour
{
    [Header("UI References")]
    [SerializeField] private Image iconImage;
    [SerializeField] private TextMeshProUGUI nameText;
    [SerializeField] private TextMeshProUGUI priceText;
    [SerializeField] private Button button;

    [Header("Màu giá theo khả năng chi trả")]
    [SerializeField] private Color affordableColor = Color.white;
    [SerializeField] private Color unaffordableColor = Color.red;

    public ItemData ItemData { get; private set; }

    public void Setup(ItemData data, Action<ItemData> onClicked)
    {
        ItemData = data;

        if (iconImage != null) iconImage.sprite = data.itemIcon;
        if (nameText != null) nameText.text = data.itemName;
        if (priceText != null) priceText.text = $"{data.price:N0} G";

        button.onClick.RemoveAllListeners();
        button.onClick.AddListener(() => onClicked?.Invoke(ItemData));
    }

    public void UpdateAffordability(int currentMoney)
    {
        if (ItemData == null) return;
        bool canAfford = currentMoney >= ItemData.price;

        if (priceText != null)
            priceText.color = canAfford ? affordableColor : unaffordableColor;

        if (button != null)
            button.interactable = canAfford;
    }
}
