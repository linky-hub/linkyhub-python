# BlocksCreateRequestStyleSurfaceGlass


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**blur** | **int** | Backdrop blur in px. Default 16. | [optional] 
**tint** | **str** | Translucent wash colour (use alpha). Default \&quot;#ffffff1f\&quot;. | [optional] 
**saturation** | **int** | Backdrop saturation %. Default 140. | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_surface_glass import BlocksCreateRequestStyleSurfaceGlass

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleSurfaceGlass from a JSON string
blocks_create_request_style_surface_glass_instance = BlocksCreateRequestStyleSurfaceGlass.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleSurfaceGlass.to_json())

# convert the object into a dict
blocks_create_request_style_surface_glass_dict = blocks_create_request_style_surface_glass_instance.to_dict()
# create an instance of BlocksCreateRequestStyleSurfaceGlass from a dict
blocks_create_request_style_surface_glass_from_dict = BlocksCreateRequestStyleSurfaceGlass.from_dict(blocks_create_request_style_surface_glass_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


