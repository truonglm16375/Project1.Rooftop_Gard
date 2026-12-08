using UnityEngine;
using UnityEngine.UI; // for Button & Image datatype
using TMPro; // for TextMeshProUGUI datatype
using System; // for Action 
public class SeedButtonUI : MonoBehaviour
{   
    [SerializeField] private Image iconImg;
    [SerializeField] private TextMeshProUGUI nameText;
    [SerializeField] private Button button;
    // Start is called once before the first execution of Update after the MonoBehaviour is created
    void Start()
    {
        
    }
    public void SetUp(SeedData data, Action<SeedData> onSeedSelected)
    {
        // Gán giá trị cho thuộc tính của button
        iconImg.sprite = data.itemIcon;
        nameText.text = data.itemName;

        button.onClick.RemoveAllListeners();
        button.onClick.AddListener(() =>
        {
            SeedMenuUI seedMenu = GetComponentInParent<SeedMenuUI>();
            UIManager.Instance.ClosePanel(seedMenu);
            onSeedSelected?.Invoke(data);
        });
    }
}
