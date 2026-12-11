# DraftsSaveRequestSeo

title, description and image (share image URL). null clears a field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**image** | **str** | Share image (og:image); null falls back to the generated card. | [optional] 

## Example

```python
from linkyhub_api.models.drafts_save_request_seo import DraftsSaveRequestSeo

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsSaveRequestSeo from a JSON string
drafts_save_request_seo_instance = DraftsSaveRequestSeo.from_json(json)
# print the JSON string representation of the object
print(DraftsSaveRequestSeo.to_json())

# convert the object into a dict
drafts_save_request_seo_dict = drafts_save_request_seo_instance.to_dict()
# create an instance of DraftsSaveRequestSeo from a dict
drafts_save_request_seo_from_dict = DraftsSaveRequestSeo.from_dict(drafts_save_request_seo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


