using UnityEngine;

[CreateAssetMenu(fileName = "NewPlantProductData", menuName = "Game Data/Plant Product Data")]
public class PlantProductData : ItemData
{
    private void Reset()
    {
        itemType = ItemType.PlantProduct;
    }
}