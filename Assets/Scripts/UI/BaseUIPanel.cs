/// BaseUIPanel được viết cho các UI nhiều thành phần, có dùng CanvasGroup
/// Các UI nhỏ lẻ vẫn có thể kế thừa tiện cho UIManager quản lý, những cần override Show() và Hide() cho hợp lý

using UnityEngine;
using UnityEngine.UI;

[RequireComponent(typeof(CanvasGroup))]
public abstract class BaseUIPanel : MonoBehaviour
{
    protected CanvasGroup canvasGroup;
    public bool IsOpen { get; protected set; }

    [Header("Base UI Settings")]
    [SerializeField] protected Button closeButton; 
    // Để trống nếu UI này không có nút tắt
    

    protected virtual void Awake()
    {
        if (closeButton != null)
        {
            closeButton.onClick.AddListener(OnCloseButtonClicked);
        }

        canvasGroup = GetComponent<CanvasGroup>();

        // Mặc định ẩn toàn bộ khi khởi tạo, UIManager sẽ quyết định mở cái nào
        HideImmediate();
    }

    public virtual void Show()
    {
        IsOpen = true;
        canvasGroup.alpha = 1f;
        canvasGroup.interactable = true;
        canvasGroup.blocksRaycasts = true;
        transform.SetAsLastSibling(); // Đưa Panel này lên lớp hiển thị trên cùng
        OnShow();
    }

    public virtual void Hide()
    {
        HideImmediate();
        OnHide();
    }

    private void HideImmediate()
    {
        IsOpen = false;
        canvasGroup.alpha = 0f;
        canvasGroup.interactable = false;
        canvasGroup.blocksRaycasts = false;
    }

    protected void OnCloseButtonClicked()
    {
        Hide();
    }

    public virtual void onCancel() { }
    protected virtual void BeforeShow() { }
    protected virtual void BeforeHide() { }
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