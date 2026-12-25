using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public class Inventory
{
    [SerializeField] private List<ItemStack> slots = new List<ItemStack>();
    public IReadOnlyList<ItemStack> Slots => slots;

    public event Action OnInventoryChanged;

    public List<ItemStack> GetItemsByType<T>() where T : ItemData
    {
        List<ItemStack> filteredList = new List<ItemStack>();
        foreach (ItemStack slot in slots)
        {
            if (slot.itemData != null && slot.itemData is T)
            {
                filteredList.Add(slot);
            }
        }
        return filteredList;
    }

    public void AddItem(ItemData itemToAdd, int amount)
    {
        if (itemToAdd == null || amount <= 0) {
            Debug.Log($"Inventory.cs: Không thể thêm {itemToAdd.itemName}.");
            return;
        }

        foreach (ItemStack slot in slots)
        {
            if (slot.itemData == itemToAdd)
            {
                slot.stock += amount;
                OnInventoryChanged?.Invoke(); 
                return;
            }
        }

        slots.Add(new ItemStack { itemData = itemToAdd, stock = amount });
        OnInventoryChanged?.Invoke();
    }

    /// <summary>
    /// Trừ vật phẩm. Trả về false nếu không đủ số lượng.
    /// </summary>
    public bool SubtractItem(ItemData itemToRemove, int amount)
    {
        if (itemToRemove == null || amount <= 0) return false;

        foreach (ItemStack slot in slots)
        {
            if (slot.itemData == itemToRemove)
            {
                if (slot.stock < amount) return false;

                slot.stock -= amount;
                if (slot.stock == 0) slots.Remove(slot);

                OnInventoryChanged?.Invoke();
                return true;
            }
        }
        return false;
    }

    public int GetItemCount(ItemData targetItem)
    {
        if (targetItem == null) return 0;

        foreach (ItemStack slot in slots)
        {
            if (slot.itemData == targetItem)
                return slot.stock;
        }
        return 0;
    }
}