using TMPro;
using UnityEngine;

public class MoneyUI : MonoBehaviour
{
    [SerializeField] private TextMeshProUGUI moneyText;
    [SerializeField] private string suffix = " G";

    private void OnEnable()
    {
        MoneyManager.OnMoneyChanged += UpdateMoneyDisplay;
        if (MoneyManager.Instance != null)
        {
            UpdateMoneyDisplay(MoneyManager.Instance.CurrentMoney);
        } 
    }

    private void OnDisable()
    {
        MoneyManager.OnMoneyChanged -= UpdateMoneyDisplay;
    }

    private void Start()
    {
        UpdateMoneyDisplay(MoneyManager.Instance.CurrentMoney);
    }

    private void UpdateMoneyDisplay(int currentMoney)
    {
        moneyText.text = $"{currentMoney:N0}{suffix}";
    }
}
