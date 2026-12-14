# PagesPlanRequestBlocksInnerStyle

Look overrides; omitted keeps the existing style. null on a field clears it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 
**background_color** | **str** | Fills the block wrapper. | [optional] 
**button_color** | **str** | Overrides the theme button colour inside this block. | [optional] 
**accent_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 
**border_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 
**radius** | **int** | Corner radius in px for this block: its wrapper, buttons and every surface in it (cards, tiles, chips, inputs, media). Overrides the theme corners. | [optional] 
**padding** | **int** | Inner padding in px. | [optional] 
**space_above** | **int** | Space above this block in px (-32 to 160); replaces the theme gap between blocks there. Unset &#x3D; the theme gap. | [optional] 
**space_below** | **int** | Space below this block in px (-32 to 160); replaces the theme gap between blocks there. Unset &#x3D; the theme gap. | [optional] 
**font_family** | [**BlocksCreateRequestStyleFontFamily**](BlocksCreateRequestStyleFontFamily.md) |  | [optional] 
**align** | **str** | Content alignment; overrides the theme default (components.spacing.align). | [optional] 
**look** | [**BlocksCreateRequestStyleLook**](BlocksCreateRequestStyleLook.md) |  | [optional] 
**media_load** | [**BlocksCreateRequestStyleMediaLoad**](BlocksCreateRequestStyleMediaLoad.md) |  | [optional] 
**surface** | [**BlocksUpdateRequestStyleSurface**](BlocksUpdateRequestStyleSurface.md) |  | [optional] 
**animation** | **str** |  | [optional] 
**animation_options** | [**BlocksCreateRequestStyleAnimationOptions**](BlocksCreateRequestStyleAnimationOptions.md) |  | [optional] 
**reveal** | **str** | How this block enters with the page&#39;s reveal on scroll (theme motion.reveal); none opts it out. Absent &#x3D; the page&#39;s style. | [optional] 
**item_stagger** | **int** | Items of this block (cards, stats, images…) enter one after another, this many ms apart (0 to 400), when the block appears. Off for reduced motion. Absent/0 &#x3D; together. | [optional] 
**effects** | [**BlocksCreateRequestStyleEffects**](BlocksCreateRequestStyleEffects.md) |  | [optional] 
**item_effects** | [**List[BlocksCreateRequestStyleItemEffectsInner]**](BlocksCreateRequestStyleItemEffectsInner.md) | Effects on one item only (the Nth link, card, image…): [{ item: 2, effects: [{ kind: \&quot;glow\&quot; }] }]. Wins over the item effects above. | [optional] 
**device** | **str** | Show the block only on this device (CSS, breakpoint 768px). Absent &#x3D; both. | [optional] 
**responsive** | [**BlocksCreateRequestStyleResponsive**](BlocksCreateRequestStyleResponsive.md) |  | [optional] 
**responsive_style** | [**BlocksCreateRequestStyleResponsiveStyle**](BlocksCreateRequestStyleResponsiveStyle.md) |  | [optional] 
**order** | [**BlocksCreateRequestStyleOrder**](BlocksCreateRequestStyleOrder.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.pages_plan_request_blocks_inner_style import PagesPlanRequestBlocksInnerStyle

# TODO update the JSON string below
json = "{}"
# create an instance of PagesPlanRequestBlocksInnerStyle from a JSON string
pages_plan_request_blocks_inner_style_instance = PagesPlanRequestBlocksInnerStyle.from_json(json)
# print the JSON string representation of the object
print(PagesPlanRequestBlocksInnerStyle.to_json())

# convert the object into a dict
pages_plan_request_blocks_inner_style_dict = pages_plan_request_blocks_inner_style_instance.to_dict()
# create an instance of PagesPlanRequestBlocksInnerStyle from a dict
pages_plan_request_blocks_inner_style_from_dict = PagesPlanRequestBlocksInnerStyle.from_dict(pages_plan_request_blocks_inner_style_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


