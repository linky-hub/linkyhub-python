# BlocksCreateRequestStyleSurfaceShadow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**preset** | **str** | Default \&quot;md\&quot;. | [optional] 
**color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 
**x** | **int** | Offset in px (hard/inner/drop shadows). | [optional] 
**y** | **int** |  | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_surface_shadow import BlocksCreateRequestStyleSurfaceShadow

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleSurfaceShadow from a JSON string
blocks_create_request_style_surface_shadow_instance = BlocksCreateRequestStyleSurfaceShadow.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleSurfaceShadow.to_json())

# convert the object into a dict
blocks_create_request_style_surface_shadow_dict = blocks_create_request_style_surface_shadow_instance.to_dict()
# create an instance of BlocksCreateRequestStyleSurfaceShadow from a dict
blocks_create_request_style_surface_shadow_from_dict = BlocksCreateRequestStyleSurfaceShadow.from_dict(blocks_create_request_style_surface_shadow_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


