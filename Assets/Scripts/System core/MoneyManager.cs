using System;
using UnityEngine;

public sealed class MoneyManager : MonoBehaviour
{
    public static MoneyManager Instance { get; private set; }
    public static event Action<int> OnMoneyChanged;

    [Header("Cài đặt tiền tệ")]
    [SerializeField] private int startingMoney = 100;

    public int CurrentMoney { get; private set; }

    // ======= Hàm test trên Inspector =======
    [ContextMenu("Test: Cộng 100 tiền")]
    public void AddTestMoney()
    {
        AddMoney(100);
        Debug.Log($"[MoneyManager] Đã cộng 100. Hiện có: {CurrentMoney}");
    }
    // =======================================

    private void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }
        Instance = this;
        CurrentMoney = startingMoney;
    }

    private void Start()
    {
        OnMoneyChanged?.Invoke(CurrentMoney);
    }

    public bool CanAfford(int amount)
    {
        return amount >= 0 && CurrentMoney >= amount;
    }

    public void AddMoney(int amount)
    {
        if (amount <= 0) return;

        CurrentMoney += amount;
        OnMoneyChanged?.Invoke(CurrentMoney);
    }

    /// <summary>
    /// Trừ tiền. Trả về false nếu không đủ tiền hoặc số tiền không hợp lệ.
    /// </summary>
    public bool SpendMoney(int amount)
    {
        if (amount < 0 || !CanAfford(amount)) return false;
        if (amount == 0) return true;

        CurrentMoney -= amount;
        OnMoneyChanged?.Invoke(CurrentMoney);
        return true;
    }

    /// <summary>
    /// Nạp lại số tiền khi Load game.
    /// </summary>
    public void LoadMoney(int savedMoney)
    {
        CurrentMoney = savedMoney;
        OnMoneyChanged?.Invoke(CurrentMoney);
    }
}
