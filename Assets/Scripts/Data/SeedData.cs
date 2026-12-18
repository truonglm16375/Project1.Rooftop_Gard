using UnityEngine;

[CreateAssetMenu(fileName = "NewSeedData", menuName = "Game Data/Seed Data")]
public class SeedData : ItemData
{
    public PlantData plantData;

    private void Reset()
    {
        itemType = ItemType.Seed;
    }
}