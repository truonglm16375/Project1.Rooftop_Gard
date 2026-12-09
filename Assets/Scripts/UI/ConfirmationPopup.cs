using UnityEngine;
using UnityEngine.UI;
using TMPro;
using System;

public class ConfirmationPopup : BaseUIPanel
{
    [Header ("Confirmation Popup settings")]
    [SerializeField] private TextMeshProUGUI messageText;
    [SerializeField] private Button confirmButton;
    [SerializeField] private Button cancelButton;

    public void Setup(string message, Action onConfirm = null, Action onCancel = null)
    {
        IsPopup = true;
        messageText.text = message;
        confirmButton.onClick.RemoveAllListeners();
        confirmButton.onClick.AddListener(() =>
        {
            UIManager.Instance.ClosePanel(this);
            if (onConfirm != null) onConfirm?.Invoke(); 
        });

        cancelButton.onClick.RemoveAllListeners();
        cancelButton.onClick.AddListener(() =>
        {
            UIManager.Instance.ClosePanel(this);
            if (onCancel != null) onCancel?.Invoke();
        });
    }

    public override void Show()
    {
        IsOpen = true;
        gameObject.SetActive(true);
    }

    protected override void HideImmediate()
    {
        IsOpen = false;
        gameObject.SetActive(false);
    }
}