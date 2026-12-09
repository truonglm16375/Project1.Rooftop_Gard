using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using System;

public class SeedMenuUI : BaseUIPanel
{
    [SerializeField] private GameObject buttonPrefab;
    [SerializeField] private Transform buttonContainer;

    void OnEnable()
    {

    }
    public void Setup(Action<SeedData> onSeedSelected)
    {
        // Xoa button cu va Instantiate button moi
        foreach (Transform child in buttonContainer) Destroy(child.gameObject);
        List<ItemStack> seedStacks = InventoryManager.Instance.GetItemsByType<SeedData>();
        foreach (ItemStack seed in seedStacks)
        {
            GameObject newBtn = Instantiate(buttonPrefab, buttonContainer);
            if (seed.itemData is SeedData seedData)
                newBtn.GetComponent<SeedButtonUI>().SetUp(seedData, onSeedSelected);
        }
    }

    protected override void OnHide()
    {
        
    }


}