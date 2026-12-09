/// BaseUIPanel được viết cho các UI nhiều thành phần, có dùng CanvasGroup
/// Các UI nhỏ lẻ vẫn có thể kế thừa tiện cho UIManager quản lý, những cần override Show() và Hide() cho hợp lý

using UnityEngine;
using UnityEngine.UI;

[RequireComponent(typeof(CanvasGroup))]
public abstract class BaseUIPanel : MonoBehaviour
{
    public bool IsOpen { get; protected set; }
    public bool IsPopup { get; protected set; } = false;

    private CanvasGroup _canvasGroup;
    protected CanvasGroup CanvasGroup
    {
        get
        {
            if (_canvasGroup == null) TryGetComponent<CanvasGroup>(out _canvasGroup);
            return _canvasGroup;
        }
    }

    [Header("Base UI Settings")]
    [SerializeField] protected Button closeButton; 
    // Để trống nếu UI này không có nút tắt
    
    public virtual void OnInit()
    {
        if (closeButton != null)
        {
            closeButton.onClick.AddListener(OnCloseButtonClicked);
        }
    }

    public virtual void Show()
    {  
        IsOpen = true;
        CanvasGroup.alpha = 1f;
        CanvasGroup.interactable = true;
        CanvasGroup.blocksRaycasts = true;
        transform.SetAsLastSibling(); // Đưa Panel này lên lớp hiển thị trên cùng
        OnShow();
    }

    public virtual void Hide()
    {
        HideImmediate();
        OnHide();
    }

    protected virtual void HideImmediate()
    {
        IsOpen = false;
        CanvasGroup.alpha = 0f;
        CanvasGroup.interactable = false;
        CanvasGroup.blocksRaycasts = false;
    }

    protected void OnCloseButtonClicked()
    {
        UIManager.Instance.ClosePanel(this);
    }

    public virtual void onCancel() { }
    protected virtual void OnShow() { }
    protected virtual void OnHide() { }

    protected virtual void OnDestroy()
    {
        if (closeButton != null)
        {
            closeButton.onClick.RemoveListener(OnCloseButtonClicked);
        }
    }
}