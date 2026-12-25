using System;
using System.Collections;
using UnityEngine;
using UnityEngine.UI;

public class ScrollPageController : MonoBehaviour
{
    [Header("UI References")]
    [SerializeField] private ScrollRect scrollRect;
    [SerializeField] private RectTransform content;
    [SerializeField] private Button nextButton;
    [SerializeField] private Button prevButton;

    [Header("Animation")]
    [SerializeField] private float smoothTime = 0.2f;

    public int CurrentIndex { get; private set; } = 0;
    public event Action<int> OnPageChanged;

    private Coroutine scrollCoroutine;

    private void Awake()
    {
        if (nextButton != null) nextButton.onClick.AddListener(NextItem);
        if (prevButton != null) prevButton.onClick.AddListener(PrevItem);
    }

    private void OnDestroy()
    {
        if (nextButton != null) nextButton.onClick.RemoveListener(NextItem);
        if (prevButton != null) prevButton.onClick.RemoveListener(PrevItem);
    }

    public void ResetPage()
    {
        CurrentIndex = 0;
        if (scrollCoroutine != null)
        {
            StopCoroutine(scrollCoroutine);
            scrollCoroutine = null;
        }
        LayoutRebuilder.ForceRebuildLayoutImmediate(content);
        scrollRect.horizontalNormalizedPosition = 0f;

        UpdateNavigationButtons();
    }

    public void NextItem()
    {
        int totalItems = content != null ? content.childCount : 0;
        if (totalItems <= 1 || CurrentIndex >= totalItems - 1) return;

        CurrentIndex = Mathf.Clamp(CurrentIndex + 1, 0, totalItems - 1);
        ScrollToIndex(CurrentIndex);
        UpdateNavigationButtons();
        OnPageChanged?.Invoke(CurrentIndex);
    }

    public void PrevItem()
    {
        int totalItems = content != null ? content.childCount : 0;
        if (totalItems <= 1 || CurrentIndex <= 0) return;

        CurrentIndex = Mathf.Clamp(CurrentIndex - 1, 0, totalItems - 1);
        ScrollToIndex(CurrentIndex);
        UpdateNavigationButtons();
        OnPageChanged?.Invoke(CurrentIndex);
    }

    public void ScrollToIndex(int index)
    {
        int totalItems = content.childCount;
        if (totalItems <= 1) return;

        CurrentIndex = Mathf.Clamp(index, 0, totalItems - 1);
        // Quy đổi index sang khoảng [0, 1] của ScrollRect
        float targetNormalizedPos = (float)CurrentIndex / (totalItems - 1);

        if (scrollCoroutine != null) StopCoroutine(scrollCoroutine);
        scrollCoroutine = StartCoroutine(SmoothScroll(targetNormalizedPos));
        UpdateNavigationButtons();
    }

    private void UpdateNavigationButtons()
    {
        int totalItems = content != null ? content.childCount : 0;
        if (prevButton != null) prevButton.interactable = CurrentIndex > 0;
        if (nextButton != null) nextButton.interactable = totalItems > 1 && CurrentIndex < totalItems - 1;
    }

    private IEnumerator SmoothScroll(float target)
    {
        float start = scrollRect.horizontalNormalizedPosition;
        float elapsed = 0f;

        while (elapsed < smoothTime)
        {
            elapsed += Time.unscaledDeltaTime;
            float t = elapsed / smoothTime;
            
            // "Phép màu" nằm ở dòng này: bẻ cong t để chạy nhanh lúc đầu và chậm dần ở cuối (Ease-Out)
            t = 1f - Mathf.Pow(1f - t, 3f); 

            scrollRect.horizontalNormalizedPosition = Mathf.Lerp(start, target, t);
            yield return null;
        }

        scrollRect.horizontalNormalizedPosition = target;
        scrollCoroutine = null;
    }

}
