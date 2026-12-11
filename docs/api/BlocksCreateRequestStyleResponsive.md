# BlocksCreateRequestStyleResponsive

Per-device settings overrides, e.g. { desktop: { layout: \"grid2\" } }. Checked against the block type’s schema.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mobile** | **object** |  | [optional] 
**desktop** | **object** |  | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_responsive import BlocksCreateRequestStyleResponsive

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleResponsive from a JSON string
blocks_create_request_style_responsive_instance = BlocksCreateRequestStyleResponsive.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleResponsive.to_json())

# convert the object into a dict
blocks_create_request_style_responsive_dict = blocks_create_request_style_responsive_instance.to_dict()
# create an instance of BlocksCreateRequestStyleResponsive from a dict
blocks_create_request_style_responsive_from_dict = BlocksCreateRequestStyleResponsive.from_dict(blocks_create_request_style_responsive_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


