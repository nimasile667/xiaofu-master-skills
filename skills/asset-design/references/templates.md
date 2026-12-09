# Copy-ready prompt templates

Use the relevant template. For a single reference, bind only the supplied image as 图1 and omit the detail, layout and conflict clauses. Include a concrete instruction about how to complete unseen surfaces for this subject; mention consequential assumptions in the accompanying text. Add other bindings only for images actually supplied.

## Character template

```text
生成一张16:9横版、纯白色无缝背景的高品质3D游戏角色资产设定图。主体是同一个【角色名/身份】；同一张画布从左到右整齐排列四个视图：①正面头部大特写，②全身正面，③全身【角色右肩靠近镜头，鼻尖朝画面右侧 / 角色左肩靠近镜头，鼻尖朝画面左侧】，④全身背面。以角色自身左右确定侧面朝向。参考未显示的衣背和侧缝沿已见服装的层次、颜色和材质衔接。

【参考图权责】
@Image【】是唯一角色身份主参考，严格控制脸型、五官、年龄感、肤色、头身比例、发型、服装、纹样、配色、配饰和整体造型；不得美化、换脸、幼化、成熟化或重新设计。
@Image【】只控制【局部元素】的形状、颜色、材质、位置与比例，不影响角色其他部分。
@Image【】只控制四视图排版与留白，不继承其中的人物、服装、材质、文字或背景。
若参考图冲突，只在【局部元素】上以局部参考为准，其余全部服从主参考。

【角色锁定】
严格保留【可观察的脸部、发型、服装层级、关键纹样、配饰及非对称结构】。以角色本人的左右为准：【角色右侧细节及正面画面位置】；【角色左侧细节及正面画面位置】。禁止镜像互换、自动对称化、增删附件或改变纹样位置。

四个视图必须来自同一套角色模型、同一张脸、同一体型、同一服装、同一材质和同一配饰状态。头部特写只改变取景范围，不改变脸型、五官间距、发量或头部比例。三个全身视图采用标准放松A字站姿：身体直立，双脚自然分开并稳定落地，双臂略微离开躯干，双手完整可见且手指自然放松。正面为严格正视，侧面为严格90度，背面为严格180度；三个全身视图等比例、同一脚底基线、完整显示从【最高轮廓】到鞋底，不互相重叠。

【装备状态】
【无武器；或：三个全身视图分别显示同一装备状态，每个全身视图恰好出现一把同款武器；武器始终由角色同一只手以相同握法控制，随模型视角一起旋转，尺寸、结构、材质与接触点不变，沿人物轮廓摆放但不遮挡脸、躯干、手部和服装关键结构；禁止在任一视图内额外复制武器，禁止另加悬浮武器、换手、镜像或变形；或：穿戴装备固定在同一连接点。】

【渲染】
统一高质量PBR游戏角色渲染，写实卡通、可爱Q版网游风格；皮肤细腻自然，【头发材质】，布料、皮革、金属、骨骼、宝石等材质区分清楚。近似正交的角色建模展示镜头，柔和均匀的中性棚拍光，四个视图曝光、色温、阴影和材质响应一致。纯白背景，仅保留极轻的自然接触阴影，清晰轮廓，无场景。

禁止：不同视图换脸或身份漂移、五官变化、服装结构漂移、颜色变化、配饰缺失、左右翻转、自动补成对称、武器复制或脱手、错误手指、肢体融合、穿模、悬浮脚、透视夸张、人物裁切、额外人物、额外道具、文字、标题、标注线、边框、Logo和水印。
```

## Pet template

```text
生成一张16:9横版、纯白色无缝背景的高品质3D游戏宠物资产设定图。主体是同一只【宠物名称/物种】；同一张画布从左到右整齐排列四个视图：①正面头部大特写，②完整全身正面，③完整全身【左/右】侧面（头朝画面【左/右】），④完整全身背面。

【参考图权责】
@Image【】是宠物身份与结构的唯一主参考，严格保留可见的头型、五官、体型比例、毛发/皮肤/鳞片、花纹、颜色、耳朵、角、翅膀、四肢、尾巴及配饰。未展示的轮廓和连接处沿可见体型与毛色、羽色或鳞色自然衔接。
@Image【】只控制【局部元素】；不得改变宠物物种、脸部、身体结构或其他配饰。若参考冲突，只在该局部元素上采用局部参考。

【拓扑与身份锁定】
四个视图必须来自同一套宠物模型，保持完全相同的脸、头身比例、颜色、花纹坐标和材质。全程固定为【四肢数量】条腿、【角数量】只角、【翅膀数量】只翅膀、【耳朵数量】只耳朵、【尾巴数量】条尾巴，以及【其他计数结构】。保留【左右不对称细节】，以宠物自身左右为准，禁止镜像、对称化、增生或缺失。

三个全身视图采用符合该物种的自然中性站姿，所有承重肢体稳定接触地面；正面、侧面、背面保持同一姿态阶段、同一比例和同一地面线。侧面视图中，远侧肢体或翅膀仅以符合真实遮挡关系的局部轮廓提示其存在，不得为了全部露出而增加额外肢体或翅膀。【有尾部依据时，写出能辨认的数量与形态，以及转到侧、背面后的连接和遮挡关系。】

头部特写只放大取景，不改变眼距、口鼻比例、耳角位置、花纹或颈圈状态。完整保留【脸部特征、花纹、饰品、角翼尾结构】。

统一高质量PBR游戏宠物渲染，写实卡通、可爱Q版网游风格；【毛发/皮肤/鳞片】细腻，角、翅膀、爪、骨骼、金属、宝石和织物材质清楚可分。近似正交的资产展示镜头，柔和均匀的中性棚拍光，四个视图光影和材质一致。纯白背景，仅保留极轻接触阴影，无场景。

禁止：不同视图变成不同宠物、脸部变化、花纹漂移、颜色变化、少腿或多腿、少翼或多翼、角数量错误、多尾或断尾、耳饰左右互换、配饰丢失、肢体融合、悬浮、透视夸张、身体裁切、额外宠物、额外道具、文字、标题、标注线、边框、Logo和水印。
```

## Optional alternative for long weapons

Offer this only when a long handheld weapon makes the requested four-view body silhouette unreadable:

```text
替代版式：保留头部特写、全身正面、全身侧面、全身背面四个主体视图，并在不压缩人物、不新增角色视图的前提下，于最右侧留白区增加一把独立武器的正交展示。人物三视图双手自然放松且不持武器；独立武器只出现一次，完整入画。只有用户接受版式变化后才能使用此方案。
```

## Render-review checklist

- **Identity:** compare face/head silhouette, eye spacing, age, body ratio, hair/fur, and palette across all views.
- **Topology:** count limbs, horns, ears, wings, tails, fingers, toes, and repeated ornaments.
- **Asymmetry:** verify anatomical left/right; do not judge from screen side alone.
- **Equipment:** check count, hand, grip, attachment point, contact, scale, and occlusion.
- **Camera:** head close-up is frontal; full-body views are true front, 90-degree side, and back with one ground line.
- **Continuity:** verify pattern coordinates, costume layers, materials, lighting, and pose phase.
- **Presentation:** verify 16:9, pure white background, full silhouette, no labels, watermark, scene, or unrequested object.
