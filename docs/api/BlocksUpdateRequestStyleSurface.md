# BlocksUpdateRequestStyleSurface

Card surface for every card-like part of this block (cards, tiles, plans, options, rows): fill, border, shadow, padding, radius, text, hover. { preset: \"glass\" } expands; explicit keys override.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**preset** | **str** | Named starting point; the other keys override it. | [optional] 
**fill** | **str** | none | solid (color) | gradient | image | glass | tint (accent/secondary wash). | [optional] 
**color** | **str** | Solid fill colour. | [optional] 
**gradient** | [**BlocksCreateRequestStyleSurfaceGradient**](BlocksCreateRequestStyleSurfaceGradient.md) |  | [optional] 
**image** | [**BlocksCreateRequestStyleSurfaceImage**](BlocksCreateRequestStyleSurfaceImage.md) |  | [optional] 
**glass** | [**BlocksCreateRequestStyleSurfaceGlass**](BlocksCreateRequestStyleSurfaceGlass.md) |  | [optional] 
**tint** | [**BlocksCreateRequestStyleSurfaceTint**](BlocksCreateRequestStyleSurfaceTint.md) |  | [optional] 
**border** | [**BlocksUpdateRequestStyleSurfaceBorder**](BlocksUpdateRequestStyleSurfaceBorder.md) |  | [optional] 
**shadow** | [**BlocksCreateRequestStyleSurfaceShadow**](BlocksCreateRequestStyleSurfaceShadow.md) |  | [optional] 
**padding** | **str** | Density. | [optional] 
**radius** | **int** | Corner radius in px (sets the card shape token). | [optional] 
**text** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 
**hover** | **str** |  | [optional] 
**hover_ms** | **int** | Hover transition in ms (off under reduced motion). | [optional] 
**accent** | **str** | Accent for this surface: icon tile, accent borders, glow. | [optional] 

## Example

```python
from linkyhub_api.models.blocks_update_request_style_surface import BlocksUpdateRequestStyleSurface

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksUpdateRequestStyleSurface from a JSON string
blocks_update_request_style_surface_instance = BlocksUpdateRequestStyleSurface.from_json(json)
# print the JSON string representation of the object
print(BlocksUpdateRequestStyleSurface.to_json())

# convert the object into a dict
blocks_update_request_style_surface_dict = blocks_update_request_style_surface_instance.to_dict()
# create an instance of BlocksUpdateRequestStyleSurface from a dict
blocks_update_request_style_surface_from_dict = BlocksUpdateRequestStyleSurface.from_dict(blocks_update_request_style_surface_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


