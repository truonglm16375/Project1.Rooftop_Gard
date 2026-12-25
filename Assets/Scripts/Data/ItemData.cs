using UnityEngine;
using System.ComponentModel;
public enum ItemType
{
    [Description("Hạt giống")] Seed,
    [Description("Nông sản")] PlantProduct,
    [Description("Nguyên liệu")] Ingredient,
    [Description("Món ăn")] Dish
}

[CreateAssetMenu(fileName = "NewItemData", menuName = "Game Data/Item Data")]
public class ItemData : ScriptableObject
{
    [Header("Thông tin cơ bản")]
    public string itemName;
    public Sprite itemIcon;
    [TextArea] public string description;

    [Header("Phân loại & Giá trị")]
    public ItemType itemType;
    [Min(0)] public int price;      // Giá mua tại cửa hàng
    [Min(0)] public int sellPrice;  // Giá bán lại 
}