# BlocksCreateRequestStyleSurfaceBorder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**width** | **int** | Default 1. | [optional] 
**style** | **str** | Default \&quot;solid\&quot;. | [optional] 
**color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 
**gradient** | **List[Optional[str]]** | Gradient border colours (replaces color). | [optional] 
**gradient_mask** | **bool** | Draw the gradient border as a masked ring, so a translucent fill shows what is behind the card, not the gradient. Default false. | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_surface_border import BlocksCreateRequestStyleSurfaceBorder

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleSurfaceBorder from a JSON string
blocks_create_request_style_surface_border_instance = BlocksCreateRequestStyleSurfaceBorder.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleSurfaceBorder.to_json())

# convert the object into a dict
blocks_create_request_style_surface_border_dict = blocks_create_request_style_surface_border_instance.to_dict()
# create an instance of BlocksCreateRequestStyleSurfaceBorder from a dict
blocks_create_request_style_surface_border_from_dict = BlocksCreateRequestStyleSurfaceBorder.from_dict(blocks_create_request_style_surface_border_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


