# DraftsSaveRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**theme** | [**PagesThemeRequestTheme**](PagesThemeRequestTheme.md) |  | [optional] 
**blocks** | [**List[DraftsSaveRequestBlocksInner]**](DraftsSaveRequestBlocksInner.md) |  | [optional] 
**translations** | [**List[DraftsSaveRequestTranslationsInner]**](DraftsSaveRequestTranslationsInner.md) | Per-language name, bio and SEO; block text goes in each block’s locales. | [optional] 
**profile** | [**DraftsSaveRequestProfile**](DraftsSaveRequestProfile.md) |  | [optional] 
**seo** | [**DraftsSaveRequestSeo**](DraftsSaveRequestSeo.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.drafts_save_request import DraftsSaveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsSaveRequest from a JSON string
drafts_save_request_instance = DraftsSaveRequest.from_json(json)
# print the JSON string representation of the object
print(DraftsSaveRequest.to_json())

# convert the object into a dict
drafts_save_request_dict = drafts_save_request_instance.to_dict()
# create an instance of DraftsSaveRequest from a dict
drafts_save_request_from_dict = DraftsSaveRequest.from_dict(drafts_save_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


