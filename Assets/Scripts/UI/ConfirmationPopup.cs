using UnityEngine;
using UnityEngine.UI;
using TMPro;
using System;

public class ConfirmationPopup : BaseUIPanel
{
    [Header ("Confirmation Popup settings")]
    [SerializeField] private TextMeshProUGUI messageText;
    [SerializeField] private Button yesButton;
    [SerializeField] private Button noButton;

    public void SetUp(string message, Action onConfirm)
    {
        messageText.text = message;
        yesButton.onClick.RemoveAllListeners();
        yesButton.onClick.AddListener(() =>
        {
            UIManager.Instance.CloseTopPanel();
            onConfirm?.Invoke(); // Thực thi hành động được truyền vào
        });

        noButton.onClick.RemoveAllListeners();
        noButton.onClick.AddListener(() =>
        {
            UIManager.Instance.CloseTopPanel();
        });
    }

    override public void Show()
    {
        IsOpen = true;
        gameObject.SetActive(true);
    }


    override public void Hide()
    {
        IsOpen = false;
        gameObject.SetActive(false);
    }
}