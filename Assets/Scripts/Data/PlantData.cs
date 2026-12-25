using UnityEngine;
using System;
using UnityEngine.Serialization;

[Serializable]
public struct PlantStateData 
{
    public PlantState state;
    public Sprite sprite;
    public int timeNeeded; // Tính theo phút (minutes)
    public bool needWater;
}

[CreateAssetMenu(fileName = "NewPlantData", menuName = "Game Data/Plant Data")]
public class PlantData : ScriptableObject
{
    [Header("Thông tin chung")]
    public string Name;
    public Sprite icon;

    [Header("Giai đoạn sinh trưởng")]
    public PlantStateData[] stateData;

    [Header("Đặc tính cây")]
    public bool canRegrow;
    public int minYield;
    public int maxYield;
    public ItemData plantProduct;

    public Sprite GetSpriteforState(PlantState target)
    {
        if (stateData == null) return null;
        foreach (var item in stateData) 
        {
            if (item.state == target) return item.sprite;
        }
        return null;
    }

    public int GetTimeNeeded(PlantState target) 
    {
        if (stateData == null) return -1;
        foreach (var item in stateData)
        {
            if (item.state == target) return item.timeNeeded;
        }
        return -1;
    }

    public PlantStateData GetPlantStateData(PlantState target, int code)
    {
        if (stateData == null) return default;
       
        for (int i = 0; i < stateData.Length; i++)
        {
            if (stateData[i].state == target)
            {
                if (code == 0) return stateData[i-1];
                if (code == 1) return stateData[i];
                else return stateData[i+1];
            }
        }

        // Trả về giá trị mặc định nếu không tìm thấy target (hoặc throw exception tùy logic của bạn)
        return default;
    }
    
    /* For future development
    public float waterRequirement; // Amount of water required for the plant to grow
    public float sunlightRequirement; // Amount of sunlight required for the plant to grow
    */
}