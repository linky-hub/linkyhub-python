# SiteUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**site_url** | **str** | e.g. https://yoursite.com/links, or \&quot;\&quot; to clear | 

## Example

```python
from linkyhub_api.models.site_update_request import SiteUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SiteUpdateRequest from a JSON string
site_update_request_instance = SiteUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(SiteUpdateRequest.to_json())

# convert the object into a dict
site_update_request_dict = site_update_request_instance.to_dict()
# create an instance of SiteUpdateRequest from a dict
site_update_request_from_dict = SiteUpdateRequest.from_dict(site_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


