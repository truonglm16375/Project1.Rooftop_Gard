using System.Collections.Generic;
using UnityEngine;

[System.Serializable]
public class RecipeIngredient
{
    public ItemData item; // Tái dùng ItemData nông sản sẵn có
    public int amount;
}

[CreateAssetMenu(fileName = "NewRecipe", menuName = "Game Data/Recipe Data")]
public class RecipeData : ScriptableObject
{
    public Sprite image;
    public int cookingTime;
    public ItemData resultDish; 

    [TextArea(3, 6)]
    public string description;     // Kiến thức dinh dưỡng, nguồn gốc, mẹo chọn đồ

    public List<RecipeIngredient> ingredients;

    [TextArea(2, 4)]
    public List<string> steps;     // Các bước nấu lần lượt
}