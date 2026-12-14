# BlocksCreateRequestStyleSurfaceImage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**fit** | **str** | Default \&quot;cover\&quot;. | [optional] 
**position** | **str** | Default \&quot;center\&quot;. | [optional] 
**overlay** | **str** | Default \&quot;#000000\&quot;. | [optional] 
**overlay_opacity** | **float** | Default 0.45. | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_surface_image import BlocksCreateRequestStyleSurfaceImage

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleSurfaceImage from a JSON string
blocks_create_request_style_surface_image_instance = BlocksCreateRequestStyleSurfaceImage.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleSurfaceImage.to_json())

# convert the object into a dict
blocks_create_request_style_surface_image_dict = blocks_create_request_style_surface_image_instance.to_dict()
# create an instance of BlocksCreateRequestStyleSurfaceImage from a dict
blocks_create_request_style_surface_image_from_dict = BlocksCreateRequestStyleSurfaceImage.from_dict(blocks_create_request_style_surface_image_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


