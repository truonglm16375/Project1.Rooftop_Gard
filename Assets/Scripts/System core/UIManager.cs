using System.Collections.Generic;
using UnityEngine;
using System;
using UnityEngine.UI;
using UnityEngine.InputSystem;


public class UIManager : MonoBehaviour
{
    [Header("Important Reference")]
    [SerializeField] private GameObject blocker;
    [SerializeField] private Button blockerButton;
    [SerializeField] private ConfirmationPopup confirmationPopup;
    [SerializeField] private SeedMenuUI seedMenu;
    [SerializeField] private InventoryUI inventory;

    private Dictionary<Type, BaseUIPanel> panelLookup = new Dictionary<Type, BaseUIPanel>();
    private Stack<BaseUIPanel> panelStack = new Stack<BaseUIPanel>();
    
    private UIManager() {}
    public static UIManager Instance { get; private set; }

    private void Awake()
    {
        if (Instance != null && Instance != this) { Destroy(gameObject); return; }
        Instance = this;

        foreach (Canvas canvas in GetComponentsInChildren<Canvas>(true))
        {
            canvas.gameObject.SetActive(true);
        }
        
        BaseUIPanel[] panels = GetComponentsInChildren<BaseUIPanel>(true);
        foreach (var panel in panels)
        {
            panelLookup[panel.GetType()] = panel;
            panel.gameObject.SetActive(true);
            panel.OnInit();
            try {
                panel.Hide();
            } catch (Exception ex)
            {
                Debug.LogError($"Không thể hide panel [{panel.name}] (Type: {panel.GetType().Name}). Lỗi: {ex}", panel);
            }
        }
    }

    private void Start()
    {
        blocker.SetActive(false);
        blockerButton.onClick.AddListener(() => {
            panelStack.Peek().onCancel();
            CloseTopPanel();
        });
    }

    private void Update()
    {
        // Bấm ESC để đóng cửa sổ trên cùng
        if (Keyboard.current != null && Keyboard.current.escapeKey.wasPressedThisFrame)
        {
            CloseTopPanel();
        }
    }

    ///
    public void OpenPanel<T>(Action<T> onSetup = null) where T : BaseUIPanel
    {
        if (!panelLookup.TryGetValue(typeof(T), out BaseUIPanel panel))
        {
            Debug.LogError($"Không tìm thấy panel {typeof(T).Name} bên dưới UIManager!");
            return;
        }
        if (panel.IsOpen) return;

        if (!panel.IsPopup && panelStack.Count > 0) {
            BaseUIPanel topPanel = panelStack.Pop();
            topPanel.Hide();
        }

        onSetup?.Invoke((T)panel); // onSetup format: panel => panel.setup()
        PushAndShow(panel);        
    }

    /// Bỏ topP khỏi stack và ẩn đi, 
    public void CloseTopPanel()
    {
        if (panelStack.Count == 0) return;
        BaseUIPanel topPanel = panelStack.Pop();
        topPanel.Hide();
        if (panelStack.Count > 0)
        {
            topPanel = panelStack.Peek();
            UpdateBlockerBehind(topPanel);
            if (!topPanel.IsOpen) topPanel.Show();
        } 
        else
        {
            //disable blocker 
            blocker.SetActive(false);
        }
    }

    public void ClosePanel(BaseUIPanel panel)
    {
        if (panelStack.Count == 0) return;
        if (panelStack.Peek() == panel) CloseTopPanel();
        else
        {
            // Trường hợp hiếm: đóng một panel nằm kẹt ở giữa stack
            panel.Hide();
            var temp = new Stack<BaseUIPanel>();
            while (panelStack.Count > 0)
            {
                var p = panelStack.Pop();
                if (p != panel) temp.Push(p);
            }
            while (temp.Count > 0) panelStack.Push(temp.Pop());
        }

        if (panelStack.Count > 0)
            UpdateBlockerBehind(panelStack.Peek());
        else
            blocker.SetActive(false);

    }

    private void PushAndShow(BaseUIPanel panel)
    {
        UpdateBlockerBehind(panel);
        panelStack.Push(panel);
        panel.Show();
    }

    private void UpdateBlockerBehind(BaseUIPanel targetPanel)
    {
        blocker.SetActive(true);
        // Bước 1: Ép panel mục tiêu lên vị trí cuối cùng (trên cùng màn hình)
        targetPanel.transform.SetAsLastSibling();
        // Bước 2: Đặt Blocker nằm ngay trước panel mục tiêu 1 bậc
        int targetIndex = targetPanel.transform.GetSiblingIndex();
        blocker.transform.SetSiblingIndex(targetIndex - 1);
    }

    public void CloseAll()
    {
        while (panelStack.Count > 0)
        {
            panelStack.Pop().Hide();
        }
    }
}   