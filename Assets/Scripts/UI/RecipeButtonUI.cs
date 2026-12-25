using System;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class RecipeButtonUI : MonoBehaviour
{
    [Header("UI References")]
    [SerializeField] private Image iconImage;
    [SerializeField] private TextMeshProUGUI nameText;
    [SerializeField] private Button button;

    [Header("Màu hiển thị trạng thái nguyên liệu")]
    [SerializeField] private Color availableIconColor = Color.white;
    [SerializeField] private Color missingIconColor = new Color(0.55f, 0.55f, 0.55f, 0.75f);
    [SerializeField] private Color availableTextColor = Color.white;
    [SerializeField] private Color missingTextColor = new Color(0.6f, 0.6f, 0.6f, 1f);

    public RecipeData Recipe { get; private set; }

    public void Setup(RecipeData recipe, Action<RecipeData> onClicked)
    {
        Recipe = recipe;

        if (iconImage != null)
            iconImage.sprite = recipe.image;

        if (nameText != null)
            nameText.text = recipe.resultDish?.itemName;

        button.onClick.RemoveAllListeners();
        button.onClick.AddListener(() => onClicked?.Invoke(Recipe));
    }

    public void UpdateAvailability(bool canCook)
    {
        if (iconImage != null)
            iconImage.color = canCook ? availableIconColor : missingIconColor;

        if (nameText != null)
            nameText.color = canCook ? availableTextColor : missingTextColor;
    }
}
