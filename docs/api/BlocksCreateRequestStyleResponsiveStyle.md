# BlocksCreateRequestStyleResponsiveStyle

Per-device style overrides: { mobile: { padding: 8, align: \"left\" }, desktop: { padding: 24 } }. Keys: padding, align, radius, spaceAbove, spaceBelow, textColor, backgroundColor. Absent = the same on both devices.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mobile** | [**BlocksCreateRequestStyleResponsiveStyleMobile**](BlocksCreateRequestStyleResponsiveStyleMobile.md) |  | [optional] 
**desktop** | [**BlocksCreateRequestStyleResponsiveStyleMobile**](BlocksCreateRequestStyleResponsiveStyleMobile.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_responsive_style import BlocksCreateRequestStyleResponsiveStyle

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleResponsiveStyle from a JSON string
blocks_create_request_style_responsive_style_instance = BlocksCreateRequestStyleResponsiveStyle.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleResponsiveStyle.to_json())

# convert the object into a dict
blocks_create_request_style_responsive_style_dict = blocks_create_request_style_responsive_style_instance.to_dict()
# create an instance of BlocksCreateRequestStyleResponsiveStyle from a dict
blocks_create_request_style_responsive_style_from_dict = BlocksCreateRequestStyleResponsiveStyle.from_dict(blocks_create_request_style_responsive_style_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


