using System.Collections.Generic;
using System.Text;
using TMPro;
using Unity.VisualScripting;
using UnityEngine;
using UnityEngine.UI;

public class CookingUI : BaseUIPanel
{
    [Header("Danh sách công thức")]
    [SerializeField] private RecipeData[] recipes;

    [Header("Cột 1 - Danh sách món ăn (ScrollView)")]
    [SerializeField] private Transform recipeButtonContainer;
    [SerializeField] private RecipeButtonUI recipeButtonPrefab;
    [SerializeField] private ScrollPageController pageController;
    [SerializeField] private RecipeData selectedRecipe;
    [SerializeField] private List<RecipeButtonUI> spawnedButtons;

    [Header("Cột 2 - Chi tiết món ăn & Nút Nấu")]
    [SerializeField] private Image detailIcon;
    [SerializeField] private TextMeshProUGUI detailNameText;
    [SerializeField] private TextMeshProUGUI detailDescriptionText;
    [SerializeField] private TextMeshProUGUI detailIngredientsText;
    [SerializeField] private TextMeshProUGUI detailStepsText;
    [SerializeField] private Button cookButton;
    [SerializeField] private TextMeshProUGUI cookButtonText;

    public override void OnInit()
    {
        if (cookButton != null)
        {
            cookButton.onClick.RemoveAllListeners();
            cookButton.onClick.AddListener(OnCookButtonClicked);
        }

        InitRecipeButtons();

        if (pageController != null)
        {
            pageController.OnPageChanged += HandlePageChanged;
            pageController.ResetPage();
        }
    }

    protected override void OnShow()
    {
        InventoryManager.OnInventoryChanged += RefreshAll;
        selectedRecipe = recipes[0];
        if (pageController != null)
            pageController.ResetPage();
        RefreshAll();
    }

    protected override void OnHide()
    {
        InventoryManager.OnInventoryChanged -= RefreshAll;
    }

    protected override void OnDestroy()
    {
        base.OnDestroy();
        if (pageController != null)
            pageController.OnPageChanged -= HandlePageChanged;
    }

    private void HandlePageChanged(int index)
    {
        if (index >= 0 && index < spawnedButtons.Count)
        {
            SelectRecipe(spawnedButtons[index].Recipe);
        }
    }

    private void InitRecipeButtons()
    {
        if (recipeButtonContainer == null || recipeButtonPrefab == null) {
            // TODO 
            return;
        }

        for (int i = recipeButtonContainer.childCount - 1; i >= 0; i--)
        {
            Transform child = recipeButtonContainer.GetChild(i);
            child.SetParent(null); // Tách ngay trong frame để childCount không bị sai
            Destroy(child.gameObject);
        }
        spawnedButtons.Clear();

        recipes = Resources.LoadAll<RecipeData>("Recipe");
        foreach (RecipeData recipe in recipes)
        {
            if (recipe == null) continue;
            RecipeButtonUI btn = Instantiate(recipeButtonPrefab, recipeButtonContainer);
            btn.Setup(recipe, SelectRecipe);
            spawnedButtons.Add(btn);
        }

        if (recipeButtonContainer is RectTransform containerRect)
        {
            LayoutRebuilder.ForceRebuildLayoutImmediate(containerRect);
        }
    }

    private void RefreshAll()
    {
        foreach (RecipeButtonUI btn in spawnedButtons)
        {
            if (btn == null || btn.Recipe == null) continue;
            btn.UpdateAvailability(CanCook(btn.Recipe));
        }

        if (selectedRecipe != null)
            DisplayRecipeDetail(selectedRecipe);
        else
            ClearDetailPanel();
    }

    private void SelectRecipe(RecipeData recipe)
    {
        selectedRecipe = recipe;
        DisplayRecipeDetail(recipe);
    }

    private void DisplayRecipeDetail(RecipeData recipe)
    {
        if (recipe == null)
        {
            ClearDetailPanel();
            return;
        }

        if (detailNameText == null || detailDescriptionText == null ||
            detailIngredientsText == null || detailStepsText == null || cookButton == null || cookButtonText == null)
        {
            Debug.LogError("Chưa gán đủ UI trong Inspector!", this);
            return;
        }

        detailNameText.text = recipe.resultDish?.itemName;
        detailDescriptionText.text = recipe.description;
        detailIngredientsText.text = BuildIngredientsText(recipe);
        detailStepsText.text = BuildStepsText(recipe);

        bool canCook = CanCook(recipe);
        cookButton.interactable = canCook;
        cookButtonText.text = canCook ? "Nấu" : "Thiếu nguyên liệu";
    }


    private void ClearDetailPanel()
    {
        if (detailNameText != null) detailNameText.text = "";
        if (detailDescriptionText != null) detailDescriptionText.text = "Chọn một món ăn để xem công thức.";
        if (detailIngredientsText != null) detailIngredientsText.text = "";
        if (detailStepsText != null) detailStepsText.text = "";

        if (cookButton != null) cookButton.interactable = false;
        if (cookButtonText != null) cookButtonText.text = "Thiếu nguyên liệu";
    }

    private bool CanCook(RecipeData recipe)
    {
        if (recipe == null || recipe.ingredients == null || InventoryManager.Instance == null) {
            // todo 
            return false;
        }

        foreach (RecipeIngredient ing in recipe.ingredients)
        {
            if (InventoryManager.Instance.GetItemCount(ing.item) < ing.amount)
                return false;
        }
        return true;
    }

    private void OnCookButtonClicked()
    {
        if (!CanCook(selectedRecipe)) return;

        // Trừ toàn bộ nguyên liệu theo công thức
        foreach (RecipeIngredient ing in selectedRecipe.ingredients) {
            if (ing.item == null || ing.amount <= 0) continue;
            InventoryManager.Instance.SubtractItem(ing.item, ing.amount);
        }

        // Cộng món ăn thành phẩm vào kho đồ
        if (selectedRecipe.resultDish != null) {
            InventoryManager.Instance.AddItem(selectedRecipe.resultDish, 1);
            Debug.Log($"[CookingUI] Đã nấu thành công: {selectedRecipe.resultDish.itemName}");
        }
        else
        {
            Debug.LogWarning($"[CookingUI] Công thức '{selectedRecipe.resultDish.itemName}' chưa gán resultDish!");
        }
    }

    private string BuildIngredientsText(RecipeData recipe)
    {
        if (recipe.ingredients == null || recipe.ingredients.Count == 0)
            return "Không cần nguyên liệu.";

        var sb = new StringBuilder();
        foreach (var ing in recipe.ingredients)
        {
            if (ing.item == null) continue;
            int owned = InventoryManager.Instance.GetItemCount(ing.item);
            bool enough = owned >= ing.amount;
            string hex = enough ? "#2E7D32" : "#B71C1C";
            sb.AppendLine($"<color={hex}>• {ing.item.itemName} ({owned}/{ing.amount})</color>");
        }
        return sb.ToString();
    }

    private string BuildStepsText(RecipeData recipe)
    {
        if (recipe.steps == null || recipe.steps.Count == 0) return "";

        var sb = new StringBuilder();
        for (int i = 0; i < recipe.steps.Count; i++)
        {
            sb.AppendLine($"{i + 1}. {recipe.steps[i]}");
        }
        return sb.ToString();
    }
}