# ExperimentsUpdateVariantRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**settings** | **object** | The full block settings; checked against the block type’s schema. | 
**weight** | **int** |  | 

## Example

```python
from linkyhub_api.models.experiments_update_variant_request import ExperimentsUpdateVariantRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ExperimentsUpdateVariantRequest from a JSON string
experiments_update_variant_request_instance = ExperimentsUpdateVariantRequest.from_json(json)
# print the JSON string representation of the object
print(ExperimentsUpdateVariantRequest.to_json())

# convert the object into a dict
experiments_update_variant_request_dict = experiments_update_variant_request_instance.to_dict()
# create an instance of ExperimentsUpdateVariantRequest from a dict
experiments_update_variant_request_from_dict = ExperimentsUpdateVariantRequest.from_dict(experiments_update_variant_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


