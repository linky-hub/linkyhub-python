# PixelsSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pixel_id** | **str** |  | 
**extra** | **Dict[str, str]** | Provider fields (see pixels.list &#x60;fields&#x60;) and &#x60;category&#x60;: analytics | marketing. | [optional] 

## Example

```python
from linkyhub_api.models.pixels_set_request import PixelsSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PixelsSetRequest from a JSON string
pixels_set_request_instance = PixelsSetRequest.from_json(json)
# print the JSON string representation of the object
print(PixelsSetRequest.to_json())

# convert the object into a dict
pixels_set_request_dict = pixels_set_request_instance.to_dict()
# create an instance of PixelsSetRequest from a dict
pixels_set_request_from_dict = PixelsSetRequest.from_dict(pixels_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


