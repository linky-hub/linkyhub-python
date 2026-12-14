# BlocksCreateRequestStyleSurfaceGradient


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Default \&quot;linear\&quot;. | [optional] 
**angle** | **int** | Default 135. | [optional] 
**stops** | [**List[BlocksCreateRequestStyleSurfaceGradientStopsInner]**](BlocksCreateRequestStyleSurfaceGradientStopsInner.md) | 2–4 colours; positions in % (spread evenly when absent). | 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_surface_gradient import BlocksCreateRequestStyleSurfaceGradient

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleSurfaceGradient from a JSON string
blocks_create_request_style_surface_gradient_instance = BlocksCreateRequestStyleSurfaceGradient.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleSurfaceGradient.to_json())

# convert the object into a dict
blocks_create_request_style_surface_gradient_dict = blocks_create_request_style_surface_gradient_instance.to_dict()
# create an instance of BlocksCreateRequestStyleSurfaceGradient from a dict
blocks_create_request_style_surface_gradient_from_dict = BlocksCreateRequestStyleSurfaceGradient.from_dict(blocks_create_request_style_surface_gradient_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


