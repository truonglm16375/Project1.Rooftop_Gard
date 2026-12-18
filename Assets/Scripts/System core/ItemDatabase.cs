using System.Collections.Generic;
using UnityEngine;

public class ItemDatabase : MonoBehaviour
{
    public static ItemDatabase Instance { get; private set; }

    private Dictionary<string, ItemData> itemLookup = new Dictionary<string, ItemData>();

    private void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }
        Instance = this;
        LoadAllItems();
    }

    private void LoadAllItems()
    {
        ItemData[] allItems = Resources.LoadAll<ItemData>("Items");

        foreach (ItemData item in allItems)
        {
            if (!itemLookup.ContainsKey(item.itemName))
                itemLookup.Add(item.itemName, item);
            else
                Debug.LogWarning($"Trùng ID vật phẩm: {item.itemName}");
        }
        
        Debug.Log($"Đã load thành công {itemLookup.Count} vật phẩm.");
    }

    public ItemData GetItemByName(string name)
    {
        if (itemLookup.TryGetValue(name, out ItemData item))
        {
            return item;
        }

        Debug.LogError($"Không tìm thấy vật phẩm có tên: {name}");
        return null;
    }

    public IEnumerable<ItemData> GetAllItems() => itemLookup.Values;
}
