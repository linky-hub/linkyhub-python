# BlocksCreateRequestStyleResponsiveStyleMobile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**padding** | **int** | Inner padding in px on this device. | [optional] 
**align** | **str** | Content alignment on this device. | [optional] 
**radius** | **int** | Corner radius in px on this device. | [optional] 
**space_above** | **int** | Space above in px on this device; replaces the gap there. | [optional] 
**space_below** | **int** | Space below in px on this device; replaces the gap there. | [optional] 
**text_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 
**background_color** | **str** | Use a colour like #4f46e5, #4f46e580 (with transparency), rgb(79 70 229 / 50%), hsl(243 75% 59%), oklch(0.51 0.23 277) or a name like white. | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_responsive_style_mobile import BlocksCreateRequestStyleResponsiveStyleMobile

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleResponsiveStyleMobile from a JSON string
blocks_create_request_style_responsive_style_mobile_instance = BlocksCreateRequestStyleResponsiveStyleMobile.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleResponsiveStyleMobile.to_json())

# convert the object into a dict
blocks_create_request_style_responsive_style_mobile_dict = blocks_create_request_style_responsive_style_mobile_instance.to_dict()
# create an instance of BlocksCreateRequestStyleResponsiveStyleMobile from a dict
blocks_create_request_style_responsive_style_mobile_from_dict = BlocksCreateRequestStyleResponsiveStyleMobile.from_dict(blocks_create_request_style_responsive_style_mobile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


