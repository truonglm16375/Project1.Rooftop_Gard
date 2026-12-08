using UnityEngine;
using TMPro;
using UnityEngine.UI;
using System;

public class InventoryButtonUI : MonoBehaviour
{
    [SerializeField] private Image iconImage;
    [SerializeField] private TextMeshProUGUI amountText;
    [SerializeField] private Button button;

    public void Setup(ItemStack stack, Action<ItemStack> onClicked)
    {
        iconImage.sprite = stack.itemData.itemIcon;
        amountText.text = stack.stock > 1 ? stack.stock.ToString() : "";

        button.onClick.RemoveAllListeners();
        button.onClick.AddListener(() => onClicked?.Invoke(stack));
    }
}