using System;
using System.Collections.Generic;
using UnityEngine;

public sealed class InventoryManager : MonoBehaviour
{
    public static InventoryManager Instance { get; private set; }
    public static event Action OnInventoryChanged;

    [SerializeField] private Inventory playerInventory = new Inventory();
    public Inventory PlayerInventory => playerInventory;

    // ======= Hàm test ================================
    [Header("Test Inspector")]
    [SerializeField] private SeedData testSeed;

    [ContextMenu("Test: Thêm 5 hạt giống vào kho")]
    public void AddTestSeed()
    {
        if (testSeed == null) return;
        AddItem(testSeed, 5);
        Debug.Log("Đã thêm 5 " + testSeed.itemName);
    }
    // =================================================

    private void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }
        Instance = this;

        BindInventoryEvents(playerInventory);
    }

    private void OnDestroy()
    {
        if (playerInventory != null)
            playerInventory.OnInventoryChanged -= HandleInventoryChanged;
    }

    private void BindInventoryEvents(Inventory target)
    {
        if (target == null) return;
        target.OnInventoryChanged -= HandleInventoryChanged;
        target.OnInventoryChanged += HandleInventoryChanged;
    }

    private void HandleInventoryChanged()
    {
        OnInventoryChanged?.Invoke();
    }

    // Các hàm bọc tiện ích để bên ngoài gọi gọn qua InventoryManager
    public IReadOnlyList<ItemStack> GetAllItems() => playerInventory.Slots;
    public List<ItemStack> GetItemsByType<T>() where T : ItemData => playerInventory.GetItemsByType<T>();
    public void AddItem(ItemData item, int amount) => playerInventory.AddItem(item, amount);
    public bool SubtractItem(ItemData item, int amount) => playerInventory.SubtractItem(item, amount);

    // Dùng cho tính năng Load game sau này
    public void LoadInventory(Inventory loadedInventory)
    {
        if (playerInventory != null)
            playerInventory.OnInventoryChanged -= HandleInventoryChanged;

        playerInventory = loadedInventory ?? new Inventory();
        BindInventoryEvents(playerInventory);
        OnInventoryChanged?.Invoke();
    }
}