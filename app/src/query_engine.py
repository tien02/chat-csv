from llama_index.core.base.response.schema import Response
from llama_index.core.schema import QueryBundle
from llama_index.core.utils import print_text
from llama_index.experimental.query_engine import PandasQueryEngine

from .utils import remove_import_lines, remove_python_after_backticks

retry = 5


class MyPandasQueryEngine(PandasQueryEngine):
    def _query(self, query_bundle: QueryBundle) -> Response:
        """Overwrite the _query method to improve the parsing quality"""
        context = self._get_table_context()

        for retry_count in range(retry):
            print_text(f"* Attempt {retry_count + 1}/{retry}...")

            pandas_response_str = self._llm.predict(
                self._pandas_prompt,
                df_str=context,
                query_str=query_bundle.query_str,
                instruction_str=self._instruction_str,
            )

            pandas_response_str = remove_python_after_backticks(pandas_response_str)
            pandas_response_str = remove_import_lines(pandas_response_str)

            if self._verbose:
                print_text(f"> Pandas Instructions:\n```\n{pandas_response_str}\n```\n")

            pandas_output = self._instruction_parser.parse(pandas_response_str)

            if self._verbose:
                print_text(f"> Pandas Output: {pandas_output}\n")

            if pandas_output != "None" and pandas_output != "":
                break

        response_metadata = {
            "pandas_instruction_str": pandas_response_str,
            "raw_pandas_output": pandas_output,
        }
        if self._synthesize_response:
            response_str = str(
                self._llm.predict(
                    self._response_synthesis_prompt,
                    query_str=query_bundle.query_str,
                    pandas_instructions=pandas_response_str,
                    pandas_output=pandas_output,
                )
            )
        else:
            response_str = str(pandas_output)

        return Response(response=response_str, metadata=response_metadata)
