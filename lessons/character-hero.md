# 让角色看向访客，又不抢走首页按钮

[原视频 BV1ZSCmzxEYN](https://www.bilibili.com/video/BV1ZSCmzxEYN/) · ハイルラプラス · 北京时间 2026-12-14 01:36:46 发布 · 单 P 同标题，总长及 P1 均 00:00:18。

## 看懂画面里的分工

00:00–00:06，Milky Green 的标题和浅色主按钮放在左侧深绿阴影上，人物在右侧亮窗前，眨眼时标题仍固定。试着遮住右半边，左侧仍能单独说明入口在哪。反过来只看右半边，人物、白花和窗光就能传达主题。这是角色主页比全屏立绘多解决的一个问题，访客可以先认出角色，同时知道下一步点哪里。

00:07–00:09 画面放大，指针移到次级播放图标附近。00:10–00:14 回到全景，00:15–00:16 人物近景。剪辑推近与网页自身缩放无法从这段录屏区分。仅凭指针与视线同时变化，也无法排除循环动画。片中没有可核实的改版前页面、提示词、模型选择器或生成过程。标题中的 GPT-6.3 Astra 只保留为作者说法。

## 自拟实现 · 给自己的角色做一个可点击的作品入口

准备一张自己可用的背景、一张透明角色图和一个真实作品地址。先关掉动效，用两栏摆好标题、入口和人物。给文字一侧叠深色渐变，亮窗保留在人物后方。若窄屏出现脸和字相压，改为文字在上、角色在下。主入口用普通链接，音乐播放单独放按钮，只有收到实际播放事件才显示暂停。

若有可独立控制的双眼图层，可以让角色轻微跟随指针。没有分层时先只做眨眼，移动整张脸会连发饰和衣领一起拉走。以下是可嵌入页面的示例，给固定的眼眶容器加 data-eye 属性，里面放一个绝对定位的瞳孔元素，初始位置用 top 和 left 设置。脚本放在容器之后。

```js
const eyes = [...document.querySelectorAll('[data-eye]')];
function centerEyes() {
  for (const eye of eyes) eye.firstElementChild.style.transform = '';
}
window.addEventListener('pointermove', e => {
  if (e.pointerType !== 'mouse' ||
      matchMedia('(prefers-reduced-motion: reduce)').matches) return centerEyes();
  for (const eye of eyes) {
    const r = eye.getBoundingClientRect();
    const dx = e.clientX - r.left - r.width / 2;
    const dy = e.clientY - r.top - r.height / 2;
    const scale = Math.min(1, Math.hypot(dx, dy) / 180);
    const angle = Math.atan2(dy, dx);
    const x = r.width * .08 * scale * Math.cos(angle);
    const y = r.height * .05 * scale * Math.sin(angle);
    eye.firstElementChild.style.transform = `translate(${x}px,${y}px)`;
  }
});
document.documentElement.addEventListener('pointerleave', centerEyes);
window.addEventListener('blur', centerEyes);
```

[MDN 的元素边界说明](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect)解释了为什么读取眼眶相对视口的位置。指针也用视口坐标，滚动后才不会算错。测固定眼眶，移动内部瞳孔，可避免下一次测量把上一次偏移又算进去。180 像素是达到最大偏移的距离。眼眶宽 50 像素，指针水平向右 90 像素，瞳孔应右移 2 像素，超过 180 像素最多移 4 像素。若露白太多，先降 0.08。

验收时把指针沿左、右、左重复移动并停住，看方向能否重复、停住时是否漂移。再用键盘 Tab 和回车进入作品，关闭动效后仍应能完成。这样才能分别验证跟随、可读性和导航。

阅读于 2026-12-16。公开字幕列表为空，本地音视频约 17.27 秒，抽看 17 帧。音轨有信号，转写整段重复，未采信。示例未在原站实测。
